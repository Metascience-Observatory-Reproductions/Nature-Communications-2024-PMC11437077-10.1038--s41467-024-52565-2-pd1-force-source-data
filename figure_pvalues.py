"""Recalculate the p-values printed on Figs. 2C, 3C, 3D and 6I from the Source Data sheets, with and without the
cells that replay.py reproduces. Two-tailed Mann-Whitney U test, as named in the legends.
Exact test conditional on ties; normal approximation (tie and continuity corrected) for Fig. 2C, whose groups
have more than 100 cells. The printed values were read off the published figures by eye."""
import csv
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu, rankdata

HERE = Path(__file__).resolve().parent
with open(HERE / "compare.csv", encoding="utf-8") as f:
    GENERATED = {(r["sheet"], r["cell"]) for r in csv.DictReader(f)}
CELLS = {}
with open(HERE / "PMC11437077-pd1-force-source-data.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        CELLS.setdefault((r["sheet"], r["column"]), []).append((float(r["published"]), (r["sheet"], r["cell"]) in GENERATED))

# sheet, column, column, comparison (figure labels), p-value printed on the figure
PAIRS = [
    ("Fig.2c", "B", "C", "BSA vs PD-L1 bead", "<0.0001"), ("Fig.2c", "B", "D", "BSA vs soluble PD-L1", "0.0188"),
    ("Fig.2c", "B", "E", "BSA vs PD-L2 bead", "<0.0001"), ("Fig.2c", "B", "F", "BSA vs soluble PD-L2", "0.0047"),
    ("Fig.2c", "C", "D", "PD-L1 bead vs soluble", "<0.0001"), ("Fig.2c", "E", "F", "PD-L2 bead vs soluble", "<0.0001"),
    ("Fig.3c", "B", "C", "PD-L1 vs PD-L2, 12 pN", "0.1754"), ("Fig.3c", "D", "E", "PD-L1 vs PD-L2, 4.7 pN", "0.4342"),
    ("Fig.3c", "B", "D", "PD-L1, 12 vs 4.7 pN", "0.4575"), ("Fig.3c", "C", "E", "PD-L2, 12 vs 4.7 pN", "0.7248"),
    ("Fig.3c", "D", "F", "PD-L1, 4.7 pN vs 4.7 pN F1/2", "<0.0001"), ("Fig.3c", "E", "G", "PD-L2, 4.7 pN vs 4.7 pN F1/2", "<0.0001"),
    ("Fig3d", "B", "C", "PD-L1 vs PD-L2, 12 pN", "0.0021"), ("Fig3d", "D", "E", "PD-L1 vs PD-L2, 4.7 pN", "<0.0001"),
    ("Fig3d", "B", "D", "PD-L1, 12 vs 4.7 pN", "0.5678"), ("Fig3d", "C", "E", "PD-L2, 12 vs 4.7 pN", "<0.0001"),
    ("Fig3d", "D", "F", "PD-L1, 4.7 pN vs 4.7 pN F1/2", "<0.0001"), ("Fig3d", "E", "G", "PD-L2, 4.7 pN vs 4.7 pN F1/2", "<0.0001"),
    ("Fig.6i", "A", "B", "WT vs box 2 (plot: K131A, sheet: A132K)", "<0.0001"), ("Fig.6i", "A", "C", "WT vs L128A/K131A", "<0.0001"),
    ("Fig.6i", "A", "D", "WT vs box 4 (plot: A132K, sheet: K131A)", "<0.0001"),
]


def exact(x, y):
    """Two-tailed p from the distribution of the midrank sum over every split of the pooled values."""
    r = np.rint(2 * rankdata(np.r_[x, y])).astype(int)
    n, total = len(x), r.sum()
    w = np.zeros((n + 1, total + 1))
    w[0, 0] = 1
    for i, v in enumerate(r):
        for k in range(min(i + 1, n), 0, -1):
            w[k, v:] += w[k - 1, : total + 1 - v]
        w /= 2
    p, mean = w[n] / w[n].sum(), n * total / len(r)
    return p[np.abs(np.arange(total + 1) - mean) >= abs(r[:n].sum() - mean) - 1e-9].sum()


def test(sheet, x, y):
    return mannwhitneyu(x, y, method="asymptotic").pvalue if sheet == "Fig.2c" else exact(x, y)


print("| sheet | comparison | printed p | all cells (n) | without generated cells (n) |\n|---|---|---|---|---|")
ok = 0
for sheet, a, b, name, printed in PAIRS:
    out = []
    for keep in (lambda g: True, lambda g: not g):
        x, y = ([v for v, g in CELLS[(sheet, c)] if keep(g)] for c in (a, b))
        out.append((test(sheet, x, y), len(x), len(y)))
    p = out[0][0]
    ok += p < 1e-4 if printed.startswith("<") else f"{p:.4f}" == printed
    print(f"| {sheet} | {name} | {printed} | " + " | ".join(f"{p:.4f} ({m}, {n})" if p >= 1e-4 else f"{p:.1e} ({m}, {n})" for p, m, n in out) + " |")
print(f"\n{ok} of {len(PAIRS)} printed p-values agree when every cell is used.")
