#!/usr/bin/env python3
"""Replay one cells file: feed its committed kappa grid to clock_certificate.py.

Usage: replay_cells.py OUT.json EPS LEVELS.json CELLS.json
"""
import json, os, subprocess, sys

out, eps, levels, cells = sys.argv[1:]
with open(cells) as fh:
    rows = json.load(fh)["cells"]
for left, right in zip(rows, rows[1:]):
    if left["cell"][1] != right["cell"][0]:
        sys.exit("cells are not contiguous")
grid = [r["cell"][0] for r in rows] + [rows[-1]["cell"][1]]
here = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.run([sys.executable, os.path.join(here, "clock_certificate.py"), out, eps, levels],
                        input=" ".join(str(k) for k in grid), text=True).returncode)
