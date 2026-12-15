"""Checks on Supplementary Table S4 that need no random-number generator.

Reads table_S4.csv (the published table) and prints numbered observations.
"""

import csv
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_S4.csv", encoding="utf-8")))
n = len(rows)


def col(name):
    return [float(r[name]) for r in rows]


lod, loq = col("LOD (mg/L)"), col("LOQ (mg/L)")
lo, hi = col("Linearity low (mg/L)"), col("Linearity high (mg/L)")
r2 = col("R2")
rec_lo, rec_hi = col("Recovery low (%)"), col("Recovery high (%)")
rsd = col("Precision (RSD%)")

print(f"Supplementary Table S4: {n} compounds\n")

# 1. LOQ below LOD
below = [(r["Compound"], r["LOD (mg/L)"], r["LOQ (mg/L)"]) for r in rows if float(r["LOQ (mg/L)"]) < float(r["LOD (mg/L)"])]
print(f"1. LOQ is below LOD in {len(below)} of {n} rows:")
for c, a, b in below:
    print(f"     {c}: LOD {a}, LOQ {b}")
ratios = sorted(q / d for q, d in zip(loq, lod))
print(f"   LOQ/LOD ratio: min {ratios[0]:.2f}, median {ratios[n // 2]:.2f}, max {ratios[-1]:.2f}")

# 2. LOD and LOQ against the lower end of the linear range
over = [r["Compound"] for r in rows if float(r["LOQ (mg/L)"]) > float(r["Linearity low (mg/L)"])]
print(f"\n2. The lower end of the linear range is below the LOQ in {len(over)} of {n} rows: {', '.join(over)}")

# 3. Column ranges
print("\n3. Column ranges (min-max):")
for name, v in [("Linearity low (mg/L)", lo), ("Linearity high (mg/L)", hi), ("R2", r2),
                ("LOD (mg/L)", lod), ("LOQ (mg/L)", loq), ("Recovery low (%)", rec_lo),
                ("Recovery high (%)", rec_hi), ("Precision (RSD%)", rsd)]:
    print(f"     {name:22s} {min(v):g} - {max(v):g}")

# 4. Repeated calibration equations
eq = defaultdict(list)
for r in rows:
    eq[r["Calibration curves"].replace(" ", "")].append(r["Compound"])
rep = {k: v for k, v in eq.items() if len(v) > 1}
print(f"\n4. {len(eq)} distinct calibration equations for {n} compounds; repeated ones:")
for k, v in rep.items():
    print(f"     {k}: {', '.join(v)}")
by_c = {r["Compound"]: r["Calibration curves"] for r in rows}
print(f"   Near-identical: B9 '{by_c['B9']}' and D4 '{by_c['D4']}'")

# 5. Response predicted by the calibration equation at the lower end of the linear range
neg = []
for r in rows:
    m = re.match(r"y=([\d.]+)x([+-]\d+)", r["Calibration curves"].replace(" ", ""))
    slope, icpt = float(m[1]), float(m[2])
    y_lo = slope * float(r["Linearity low (mg/L)"]) + icpt
    if y_lo < 0:
        neg.append(r["Compound"])
print(f"\n5. The calibration equation gives a negative response at the lower end of the linear range "
      f"in {len(neg)} of {n} rows: {', '.join(neg)}")
