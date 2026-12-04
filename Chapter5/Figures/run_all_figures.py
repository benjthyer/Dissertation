#!/usr/bin/env python3
"""
run_all_figures.py -- regenerate everything under Chapter 5's Figures/generated/
and the auto-generated LaTeX in Writing/.

    fig_photo60_deformation.py        generated/photo60_deformation_schematic.{pdf,png}
    write_chapter5_data_table.py      Writing/chapter5_data_table.tex (from Tables/*.xlsx)
    write_chapter5_photo_album.py      generated/field_photos/DrBV<n>.jpg (print-resolution
                                       copies of source/Draaikraal_Photos) and the photo
                                       album / index .tex files in Writing/

The photo-album step skips photos whose downsampled copy already exists, so
reruns are quick; the first run after ``make clean-figures`` downsamples every
photo again from source/.

Usage
-----
    python run_all_figures.py [--list] [--only SCRIPT ...] [--skip SCRIPT ...] [--stop-on-error]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

FIGURES_DIR = Path(__file__).resolve().parent
SCRIPTS = ["fig_photo60_deformation.py", "write_chapter5_data_table.py", "write_chapter5_photo_album.py"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", metavar="SCRIPT")
    ap.add_argument("--skip", nargs="+", metavar="SCRIPT", default=[])
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--stop-on-error", action="store_true")
    args = ap.parse_args()

    if args.only and set(args.only) - set(SCRIPTS):
        print(f"--only named unknown scripts: {', '.join(sorted(set(args.only) - set(SCRIPTS)))}", file=sys.stderr)
        return 1
    scripts = [s for s in SCRIPTS if (not args.only or s in args.only) and s not in args.skip]
    if args.list:
        print("\n".join(f"  {s}" for s in scripts))
        return 0

    failed, total = [], 0.0
    for s in scripts:
        print(f"--- {s} " + "-" * max(0, 60 - len(s)), flush=True)
        t0 = time.monotonic()
        rc = subprocess.run([sys.executable, s], cwd=FIGURES_DIR).returncode
        dt = time.monotonic() - t0
        total += dt
        print(f"[{'OK' if rc == 0 else 'FAILED'}] {s} ({dt:.1f}s)\n", flush=True)
        if rc != 0:
            failed.append(s)
            if args.stop_on_error:
                break
    print("=" * 70)
    print(f"Summary: {len(scripts) - len(failed)} succeeded, {len(failed)} failed, {total:.1f}s total")
    for s in failed:
        print(f"  - {s}")
    print("=" * 70)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
