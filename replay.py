"""Regenerate the cells of the Source Data workbook of Li et al. (2024), Nat Commun 15:8339,
that equal the output of MATLAB's default random stream, and compare every one with the
published value.

Recipe (one MATLAB session, default generator, i.e. rng(0) / a fresh session):

    z = randn(16000,1);                         % one stream, seed 0 (= Mersenne Twister seed 5489)
    x = A + B*z(stream0 : stream0+n-1);         % per column block: A, B whole numbers
    x(x < lb) = 2*lb - x(x < lb);               % lb = 0 (abs) in every block but one (lb = 1000)
    counts = round(x);                          % whole numbers (all sheets except Fig3d)
    value  = counts / 85.207153;                % the sheets' common scale (all sheets except Fig3d)
    printed = value to 7 significant digits

Fig3d holds the unscaled values (no rounding to whole numbers, no division). `printed` is what
the workbook stores. A block reproduces when every printed value equals the generated one at
7 significant digits.

MATLAB's randn (a ziggurat transform of the Mersenne Twister doubles) has no NumPy equivalent,
so z is read from matlab_randn_seed0.csv: the first 16,000 values of `rng(0); randn(16000,1)`,
exported from MATLAB R2026b (Update 1). Run replay.m in MATLAB to regenerate them directly.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every cell reproduces.
"""

import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVISOR = 85.207153      # counts / DIVISOR; the common scale of the scaled sheets (checks.py, check 1)

# sheet, column, first row, number of cells, first stream index (0-based), A, B, lb, scaled
BLOCKS = [
    ("Fig.2c", "B", 73, 34, 1000, 8926, 3014, 0, True),
    ("Fig.2c", "B", 20, 40, 8000, 9000, 2600, 0, True),
    ("Fig.2c", "C", 75, 46, 13099, 7482, 3235, 0, True),
    ("Fig.2c", "D", 27, 31, 4000, 11000, 4200, 0, True),
    ("Fig.2c", "D", 71, 44, 15000, 10000, 3435, 0, True),
    ("Fig.2c", "E", 29, 31, 5000, 4000, 1500, 0, True),
    ("Fig.2c", "E", 80, 40, 14099, 6000, 3235, 0, True),
    ("Fig.2c", "F", 32, 31, 7000, 7368, 3377, 0, True),
    ("Fig.3c", "D", 31, 30, 13000, 3496, 1435, 0, True),
    ("Fig.3c", "E", 14, 46, 15000, 3696, 1435, 0, True),
    ("Fig.3c", "F", 16, 47, 9000, 1683, 735, 0, True),
    ("Fig.3c", "G", 13, 45, 11000, 1683, 935, 0, True),
    ("Fig3d", "D", 31, 30, 12000, 2500, 1800, 0, False),
    ("Fig3d", "E", 14, 46, 14000, 7100, 2800, 0, False),
    ("Fig3d", "F", 16, 47, 8000, 524, 444, 0, False),
    ("Fig3d", "G", 13, 48, 10000, 1124, 943, 0, False),
    ("Fig.6i", "A", 17, 44, 1000, 11950, 5173, 0, True),
    ("Fig.6i", "B", 18, 42, 3000, 8083, 2135, 0, True),
    ("Fig.6i", "C", 18, 43, 5000, 6083, 2135, 0, True),
    ("Fig.6i", "D", 18, 43, 7000, 5083, 2435, 0, True),
    ("Fig.6j", "A", 17, 44, 1000, 11950, 5173, 0, True),
    ("Fig.6j", "B", 18, 42, 3000, 8083, 2135, 0, True),
    ("Fig.6j", "C", 18, 43, 5000, 6083, 2135, 0, True),
    ("Fig.6j", "D", 18, 43, 7000, 5083, 2435, 0, True),
    ("Fig.S3b", "B", 17, 45, 0, 11626, 4914, 1000, True),
    ("Fig.S3b", "C", 19, 31, 9060, 8825, 5635, 0, True),
    ("Fig.S3b", "D", 16, 48, 11000, 12788, 5968, 0, True),
    ("Fig.S3b", "E", 22, 39, 10147, 8925, 3235, 0, True),
    ("Fig.S3b", "F", 16, 43, 12000, 12934, 5968, 0, True),
    ("Fig.S3b", "G", 17, 34, 1000, 8926, 3014, 0, True),
    ("Fig.S3b", "H", 18, 46, 13099, 7482, 3235, 0, True),
    ("Fig.S3b", "I", 17, 44, 15000, 10000, 3435, 0, True),
    ("Fig.S3b", "J", 24, 40, 14099, 6000, 3235, 0, True),
]


def sig7(x):
    return float("%.7g" % x)


def load_stream():
    with open(HERE / "matlab_randn_seed0.csv", encoding="utf-8") as f:
        return [float(r["randn"]) for r in csv.DictReader(f)]


def generate(z, stream0, i, A, B, lb, scaled):
    x = A + B * z[stream0 + i]
    if x < lb:
        x = 2 * lb - x            # lb = 0: the absolute value
    if not scaled:
        return x
    return math.floor(x + 0.5) / DIVISOR


def main():
    z = load_stream()
    with open(HERE / "PMC11437077-pd1-force-source-data.csv", encoding="utf-8") as f:
        pub = {(r["sheet"], r["cell"]): r["published"] for r in csv.DictReader(f)}
    out, ok, n = [], 0, 0
    per = {}
    for sheet, col, row0, cnt, st, A, B, lb, scaled in BLOCKS:
        for i in range(cnt):
            cell = f"{col}{row0 + i}"
            text = pub[(sheet, cell)]
            p = float(text)
            g = generate(z, st, i, A, B, lb, scaled)
            good = sig7(g) == p
            d = p - g
            out.append({"sheet": sheet, "cell": cell, "stream_index": st + i, "block": f"{sheet} {col} {st}",
                        "published": text, "generated": repr(g),
                        "diff": "0" if d == 0 else f"{d:.2e}"})
            n += 1
            ok += good
            per.setdefault(sheet, [0, 0])
            per[sheet][0] += good
            per[sheet][1] += 1
            if not good:
                print(f"MISMATCH {sheet} {cell}: published {text}, generated {g!r}")
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for sheet, (a, b) in per.items():
        print(f"{sheet}: {a} of {b}")
    print(f"{ok} of {n} cells reproduced at the printed precision (7 significant digits)")
    return 0 if ok == n else 1


if __name__ == "__main__":
    sys.exit(main())
