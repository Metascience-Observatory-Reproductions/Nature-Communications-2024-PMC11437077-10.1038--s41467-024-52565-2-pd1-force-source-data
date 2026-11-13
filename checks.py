"""Consistency checks on the Source Data workbook values that need no random-number generator.
Reads PMC11437077-pd1-force-source-data.csv (every numeric cell of sheets Fig.2c, Fig.3c, Fig3d,
Fig.6i, Fig.6j and Fig.S3b) and the block table of replay.py (only for the list of reproduced rows)."""

import collections
import csv
import math
from pathlib import Path

from replay import BLOCKS, DIVISOR, sig7

HERE = Path(__file__).resolve().parent
with open(HERE / "PMC11437077-pd1-force-source-data.csv", encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))
COL = collections.defaultdict(dict)          # (sheet, column) -> {row: text}
for r in ROWS:
    COL[(r["sheet"], r["column"])][int(r["row"])] = r["published"]
SHEETS = ["Fig.2c", "Fig.3c", "Fig3d", "Fig.6i", "Fig.6j", "Fig.S3b"]
SCALED = [s for s in SHEETS if s != "Fig3d"]
REPRO = collections.defaultdict(set)         # (sheet, column) -> rows reproduced by replay.py
for sheet, col, r0, n, *_ in BLOCKS:
    REPRO[(sheet, col)].update(range(r0, r0 + n))


def head(t):
    print(f"\n{t}")


print(f"{len(ROWS)} numeric cells in six sheets; replay.py reproduces {sum(len(v) for v in REPRO.values())}.")

# 1 ---------------------------------------------------------------------------------------------
head("1. Every value on sheets Fig.2c, Fig.3c, Fig.6i, Fig.6j and Fig.S3b is a whole number divided by one constant")
lo, hi, bad, tot = 0.0, 1e9, 0, 0
for r in ROWS:
    if r["sheet"] not in SCALED:
        continue
    v = float(r["published"])
    k = round(v * DIVISOR)
    tot += 1
    if k < 1 or sig7(k / DIVISOR) != v:
        bad += 1
        continue
    hw = 0.5 * 10 ** (math.floor(math.log10(v)) - 6)     # half the 7-significant-digit step
    lo, hi = max(lo, k / (v + hw)), min(hi, k / (v - hw))
print(f"   {tot - bad} of {tot} cells equal k/{DIVISOR} to 7 significant digits for a whole number k "
      f"(k from 1 to {max(round(float(r['published']) * DIVISOR) for r in ROWS if r['sheet'] in SCALED)}).")
print(f"   The constants consistent with all of them lie in [{lo:.7f}, {hi:.7f}]; "
      f"{DIVISOR} is inside: {lo <= DIVISOR <= hi}.")
d3 = [float(r["published"]) for r in ROWS if r["sheet"] == "Fig3d"]
print(f"   Sheet Fig3d: {sum(sig7(round(v * DIVISOR) / DIVISOR) == v for v in d3)} of {len(d3)} cells fit the same scale "
      f"(about as many as chance: the sheet is not on it).")

# 2 ---------------------------------------------------------------------------------------------
head("2. Cells per column against the n in the figure legends")
legend = {"Fig.2c": ("114, 111, 115, 116, 114 (cells)", "BCDEF"),
          "Fig.3c": ("57, 59, 58, 57, 60, 58", "BCDEFG"),
          "Fig3d": ("57, 59, 58, 57, 60, 58", "BCDEFG"),
          "Fig.6i": ("59, 58, 59, 59 (WT, A132K, L128A/K131A, K131A)", "ABCD"),
          "Fig.6j": ("59, 58, 59, 59 (WT, A132K, L128A/K131A, K131A)", "ABCD")}
for sheet, (txt, cols) in legend.items():
    print(f"   {sheet}: legend n = {txt}; numeric cells per column {', '.join(str(len(COL[(sheet, c)])) for c in cols)}")

# 3 ---------------------------------------------------------------------------------------------
head("3. Sheets Fig.6i and Fig.6j")
same = sum(COL[("Fig.6i", c)] == COL[("Fig.6j", c)] for c in "ABCD")
print(f"   {same} of 4 columns are identical cell for cell ({sum(len(COL[('Fig.6i', c)]) for c in 'ABCD')} values each). "
      "The Fig. 6 legend gives I as cell spreading area and J as tension signal.")

# 4 ---------------------------------------------------------------------------------------------
head("4. Sheet Fig.S3b, 'B16F10 media' columns G-K, against sheet Fig.2c columns B-F")
for g, c in zip("GHIJK", "BCDEF"):
    s3, f2 = COL[("Fig.S3b", g)], COL[("Fig.2c", c)]
    offs = collections.Counter(r2 - r3 for r3, v in s3.items() for r2, w in f2.items() if v == w)
    off, cnt = offs.most_common(1)[0]
    print(f"   S3b column {g} ({len(s3)} values): {cnt} of them equal the Fig.2c column {c} value {off} rows lower, "
          f"{sum(v in set(f2.values()) for v in s3.values())} of {len(s3)} occur in that column")

# 5 ---------------------------------------------------------------------------------------------
head("5. Repeated values")
for sheet in SCALED:
    reps = []
    for (sh, col), cells in COL.items():
        if sh != sheet:
            continue
        seen = {}
        for row in sorted(cells):
            v = cells[row]
            if v in seen:
                reps.append((col, seen[v], row, v))
            seen.setdefault(v, row)
    if reps:
        print(f"   {sheet}: {len(reps)} value(s) repeated within a column: "
              + "; ".join(f"{c}{a}={c}{b} ({v})" for c, a, b, v in reps[:8]) + (" ..." if len(reps) > 8 else ""))
for rr in ROWS:
    if rr["sheet"] == "Fig.S3b" and rr["cell"] == "B62":
        print(f"   Fig.S3b B62 = {rr['published']}, which also appears in Fig.2c: "
              f"{[x['cell'] for x in ROWS if x['sheet'] == 'Fig.2c' and x['published'] == rr['published']]}")

# 6 ---------------------------------------------------------------------------------------------
head("6. Sheet Fig3d: printed decimals per row (1 decimal at the top of a column, more below)")
for c in "BCDEFG":
    cells = COL[("Fig3d", c)]
    dec = {r: (len(v.split(".")[1]) if "." in v else 0) for r, v in cells.items()}
    first = min((r for r, d in dec.items() if d >= 3), default=None)
    rep = sorted(REPRO[("Fig3d", c)])
    print(f"   column {c}: first row with 3 or more decimals {first}; replay.py rows "
          f"{rep[0] if rep else '-'}-{rep[-1] if rep else '-'}; rows 3-12 have at most 1 decimal: "
          f"{all(dec[r] <= 1 for r in range(3, 13) if r in dec)}")

# 7 ---------------------------------------------------------------------------------------------
head("7. Cells not reproduced by replay.py, as runs of rows per column")
tot_un = 0
for sheet in SHEETS:
    parts = []
    for (sh, col), cells in sorted(COL.items()):
        if sh != sheet:
            continue
        un = sorted(r for r in cells if r not in REPRO[(sh, col)])
        runs = []
        for r in un:
            if runs and r == runs[-1][1] + 1:
                runs[-1][1] = r
            else:
                runs.append([r, r])
        tot_un += len(un)
        if un:
            parts.append(f"{col}: " + ",".join(f"{a}-{b}" if a != b else str(a) for a, b in runs) + f" ({len(un)})")
    print(f"   {sheet}: " + "; ".join(parts))
print(f"   {tot_un} cells in all.")
