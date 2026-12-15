"""Regenerate the numeric columns of Supplementary Table S4 (Du et al., Foods 2026) with NumPy.

One program, seeded once with np.random.seed(42) (here: RandomState(42)), draws nine columns of
37 values in table order. Each generated value is rounded to the column's printed precision and
compared with table_S4.csv. Writes compare.csv (published, generated, diff for every cell) and
exits non-zero if any cell differs.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 37  # compounds A1-F1

# column name in table_S4.csv, decimals printed, generated values (filled below)
rs = np.random.RandomState(42)
GEN = {}
GEN["Linearity low (mg/L)"] = (2, rs.uniform(0.1, 1.0, N))        # draws 0-36
GEN["Linearity high (mg/L)"] = (0, rs.uniform(50, 200, N))        # draws 37-73
GEN["R2"] = (3, rs.uniform(0.995, 0.999, N))                      # draws 74-110
GEN["LOD (mg/L)"] = (3, rs.uniform(0.01, 0.1, N))                 # draws 111-147
GEN["LOQ (mg/L)"] = (3, rs.uniform(0.03, 0.3, N))                 # draws 148-184
GEN["Recovery low (%)"] = (0, rs.randint(92, 98, N))              # 32-bit words 370-
GEN["Recovery high (%)"] = (0, rs.randint(102, 108, N))           # ... -469
words_used = rs.get_state()[2]                                    # 470 words = 235 doubles
GEN["Precision (RSD%)"] = (2, rs.uniform(1.5, 4.0, N))            # draws 235-271

rows = list(csv.DictReader(open(HERE / "table_S4.csv", encoding="utf-8")))
assert len(rows) == N

out = []
counts = {}
for i, r in enumerate(rows):
    o = {"Row": r["Row"], "Compound": r["Compound"]}
    for col, (dec, g) in GEN.items():
        pub = float(r[col])
        gen = g[i]
        printed = round(float(gen), dec) if dec else int(np.round(gen))
        ok = abs(printed - pub) < 1e-9
        c = counts.setdefault(col, [0, 0])
        c[0] += ok
        c[1] += 1
        d = pub - float(gen)
        o[f"{col}_published"] = r[col]
        o[f"{col}_generated"] = repr(gen.item())
        o[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(o)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"Supplementary Table S4, NumPy RandomState(42); recovery draws end at 32-bit word {words_used}")
for col, (ok, n) in counts.items():
    print(f"  {col:24s} {ok:2d} of {n} reproduced")
tot_ok = sum(c[0] for c in counts.values())
tot = sum(c[1] for c in counts.values())
print(f"{tot_ok} of {tot} cells reproduced at the printed precision.")
sys.exit(0 if tot_ok == tot else 1)
