#!/usr/bin/env python3
"""
run_all_figures.py -- regenerate every Chapter 4 figure (and the LaTeX macro
files written next to them) into Figures/generated/.

Chapter 4 has no fig_*.py naming convention (its scripts were written against
the installed ``ngibbs`` package one at a time), so the figure scripts are
listed explicitly below, in dependency order. Every script is run without
arguments from this directory.

Scripts that need the nGibbs environment (torch, ngibbs, petthermotools) are
marked in the table; run the whole thing with that interpreter, e.g.
    PYTHON=C:/.../torch-env/python.exe make figures-ch4

What this does NOT do (see ``make benchmarks`` / ``make listings``):
  * rerun the timing benchmarks (performance_benchmarking.py,
    benchmark_ptt_vs_ngibbs.py, benchmark_hefesto.sh). They are
    machine-specific and take hours; their CSVs in source/laptop_performance/
    and source/desktop_performance/ are measurements, and the plot scripts
    below only re-plot them.
  * run the \\lstinputlisting scripts (nGibbsPhaseDiagram.py,
    nGibbsEarthMantle.py); those are cached by run_cached_listing.py.
  * the quality / results tables in ../Tables (make_quality_tables.py etc.).

Usage
-----
    python run_all_figures.py                  # run everything
    python run_all_figures.py --list
    python run_all_figures.py --only fig_thermal_softplus.py ngibbs_thesis_plots.py
    python run_all_figures.py --skip px_sp_legality_figure.py
    python run_all_figures.py --stop-on-error

Exit code is 0 if every script succeeded, 1 if any failed.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

FIGURES_DIR = Path(__file__).resolve().parent

# (script, extra args, needs the nGibbs environment)
STEPS = [
    # Self-contained plots (numpy/matplotlib only; affinity_transect.csv is read from source/).
    ("fig_affinity_activation.py", [], False),
    ("fig_affinity_loss.py", [], False),
    ("fig_thermal_softplus.py", [], False),
    ("fig_affinity_vs_extrapolation.py", [], False),
    # Model-driven figures and macros (installed ngibbs package).
    ("ngibbs_thesis_plots.py", [], True),       # density clouds, sections, EOS terms + *_macros.tex
    ("liquid_harker_melts.py", [], True),
    ("phase_sections_alphamelts_versions.py", [], True),
    ("nGibbsEarthMantle_plots.py", [], True),
    ("make_bulk_reconstruction_figures.py", [], True),
    ("fig_mass_balance_G_hist.py", [], True),
    ("plot_temperature_model_parity.py", [], True),   # also writes temperature_model_parity_metrics.tex
    ("px_sp_legality_figure.py", [], True),
    # Re-plots of the saved benchmark CSVs (no model needed).
    ("performance_benchmarking_plot_only.py", [], False),
    ("performance_benchmarking_plot_only.py", ["--buildup"], False),
    ("plot_benchmark_combined.py", [], False),
    ("plot_melts_props_benchmark.py", [], False),
]


def _label(script: str, args: list[str]) -> str:
    return " ".join([script, *args])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", metavar="SCRIPT")
    ap.add_argument("--skip", nargs="+", metavar="SCRIPT", default=[])
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--stop-on-error", action="store_true")
    args = ap.parse_args()

    known = {s for s, _, _ in STEPS}
    if args.only:
        missing = set(args.only) - known
        if missing:
            print(f"--only named unknown scripts: {', '.join(sorted(missing))}", file=sys.stderr)
            return 1
    steps = [st for st in STEPS
             if (not args.only or st[0] in args.only) and st[0] not in args.skip]

    if args.list:
        for script, extra, needs_env in steps:
            print(f"  {_label(script, extra):55s} {'[nGibbs env]' if needs_env else ''}")
        return 0

    results = []
    for script, extra, _ in steps:
        label = _label(script, extra)
        print(f"--- {label} " + "-" * max(0, 60 - len(label)), flush=True)
        t0 = time.monotonic()
        rc = subprocess.run([sys.executable, script, *extra], cwd=FIGURES_DIR).returncode
        dt = time.monotonic() - t0
        print(f"[{'OK' if rc == 0 else 'FAILED'}] {label} ({dt:.1f}s)\n", flush=True)
        results.append((label, rc, dt))
        if rc != 0 and args.stop_on_error:
            print("Stopping early (--stop-on-error).")
            break

    failed = [r for r in results if r[1] != 0]
    print("=" * 70)
    print(f"Summary: {len(results) - len(failed)} succeeded, {len(failed)} failed, "
          f"{sum(r[2] for r in results):.1f}s total")
    for label, rc, _ in failed:
        print(f"  - {label} (exit {rc})")
    print("=" * 70)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
