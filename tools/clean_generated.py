#!/usr/bin/env python3
"""
clean_generated.py -- remove script-generated output from Chapter<N>/Figures/generated/.

Usage:
    python tools/clean_generated.py 1 2 3 4 5 A

generated/ holds only what the Figures/ scripts can recreate (and is gitignored),
so it is deleted wholesale. Anything that cannot be recreated by running a script --
hand-provided inputs, benchmark timings measured on a particular machine, data
exported from other repos -- belongs in Figures/source/ (tracked), which this never
touches. Chapter 4 follows the same rule: its timing CSVs live in
source/laptop_performance/ and source/desktop_performance/.

Python rather than rm/rmdir so it behaves the same under cmd.exe, PowerShell
and POSIX shells (see the Makefile header).
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    for c in sys.argv[1:]:
        gen = ROOT / f"Chapter{c}" / "Figures" / "generated"
        if gen.is_dir():
            shutil.rmtree(gen, ignore_errors=True)
            print(f"removed {gen.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
