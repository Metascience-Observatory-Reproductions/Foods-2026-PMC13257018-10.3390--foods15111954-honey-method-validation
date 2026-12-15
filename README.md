# Reproducing data in "Authenticity Assessment of Five Monofloral Honeys Based on Phytochemical Profiles" with a random number generator

**Summary**

- All 296 numeric cells of Supplementary Table S4, the HPLC method-validation table for 37
  compounds (A1–F1), equal the output of NumPy's legacy generator seeded with 42: lower and upper
  end of the linear range, R², LOD, LOQ, the two ends of the recovery range, and precision (RSD%).
- One program reproduces the whole table: after `np.random.seed(42)` it draws eight columns of 37
  values in the table's column order, with `np.random.uniform` for the decimal columns and
  `np.random.randint` for the recovery ranges, and rounds them to the printed precision.
- The paper presents the table as the validation of its analytical method: "The analytical
  method was further validated in terms of linearity, limits of detection (LOD), limits of
  quantification (LOQ), recovery, and precision." It does not say the values were simulated.
- Because each column was drawn on its own, LOQ is below LOD in 3 of the 37 rows (A5, B9, C7).
- The table's last column, the calibration equations, is not reproduced by the generator.

**Paper.** Yinan Du, Xinyue Du, Yue Wang, Hongcheng Zhang, Jiangtao Qiao, Yuncai Lu.
"Authenticity Assessment of Five Monofloral Honeys Based on Phytochemical Profiles." *Foods*
2026; 15(11): 1954.
[doi:10.3390/foods15111954](https://doi.org/10.3390/foods15111954) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13257018).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the paper's supplementary material from
   <https://www.mdpi.com/article/10.3390/foods15111954/s1> (also in Europe PMC as
   `foods-15-01954-s001.zip`). Open the PDF `foods-4318478-supplementary.pdf` inside it and go
   to "Supplement Table S4. Method validation parameters for the compounds identified in five
   types of honey" on pages 7–8. The values are the 37 rows A1 to F1, columns "Linearity
   (mg/L)" (two numbers, low–high), "R²", "LOD (mg/L)", "LOQ (mg/L)", "Recovery (%)" (two
   numbers, low–high) and "Precision (RSD%)". `table_S4.csv` in this repository is a
   transcription of the whole table, including the "Calibration curves" column, so you can check
   it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Foods-2026-PMC13257018-10.3390--foods15111954-honey-method-validation.git
   cd Foods-2026-PMC13257018-10.3390--foods15111954-honey-method-validation
   ```
3. **Install.** You need Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S4, NumPy RandomState(42); recovery draws end at 32-bit word 470
     Linearity low (mg/L)     37 of 37 reproduced
     Linearity high (mg/L)    37 of 37 reproduced
     R2                       37 of 37 reproduced
     LOD (mg/L)               37 of 37 reproduced
     LOQ (mg/L)               37 of 37 reproduced
     Recovery low (%)         37 of 37 reproduced
     Recovery high (%)        37 of 37 reproduced
     Precision (RSD%)         37 of 37 reproduced
   296 of 296 cells reproduced at the printed precision.
   ```
   Success is the last line `296 of 296 cells reproduced` and exit status 0. The script also
   writes `compare.csv`, with the published value, the exact generated value and their
   difference for every cell.
5. **Check it by hand, without this repository's code.** Paste this into a Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   low = np.random.uniform(0.1, 1.0, 37)       # Linearity, lower end (mg/L)
   high = np.random.uniform(50, 200, 37)       # Linearity, upper end (mg/L)
   r2 = np.random.uniform(0.995, 0.999, 37)    # R2
   lod = np.random.uniform(0.01, 0.1, 37)      # LOD (mg/L)
   print(np.round(low[:3], 2), np.round(high[:3]), np.round(r2[:3], 3), np.round(lod[:3], 3))
   ```
   It prints `[0.44 0.96 0.76] [ 65. 153. 116.] [0.998 0.998 0.998] [0.025 0.094 0.083]`. In
   Table S4:
   - linearity of A1, A2, A3: "0.44–65", "0.96–153", "0.76–116";
   - R² of A1, A2, A3: 0.998, 0.998, 0.998;
   - LOD of A1, A2, A3: 0.025, 0.094, 0.083 mg/L.

## Table

Supplementary Table S4 has one row for each of the 37 compounds the paper identifies in the five
honeys (A1 chlorogenic acid to F1 caffeine; the compound names are in Table 1 of the article).
Its caption: "Method validation parameters for the compounds identified in five types of honey,
including linearity, R², LOD, LOQ, recovery, and precision (RSD%)."

The Methods describe it (section 2.4, "Analyses of Phytochemicals via HPLC-PDA and
HPLC-QTOF-MS/MS"): "Quantitative analysis was performed using external calibration based on
chromatographic peak areas monitored at 270 nm" and "The analytical method was further validated
in terms of linearity, limits of detection (LOD), limits of quantification (LOQ), recovery, and
precision. Detailed validation data are provided in Supplementary Table S3." The table with these
data is labelled S4 in the supplementary PDF and in the article's list of supplementary
materials; S3 there is "Analysis of compound content in five types of raw honey samples".

The Data Availability Statement reads: "The data used to support the findings of this study can
be made available by the corresponding authors upon request."

## Finding

The eight numeric columns, in the order they are printed, are one NumPy program:

```python
import numpy as np

N = 37                     # compounds A1-F1, in table order

np.random.seed(42)         # one seed for the whole table

# Linearity (mg/L), lower end, 2 decimals
linearity_low = np.round(np.random.uniform(0.1, 1.0, N), 2)

# Linearity (mg/L), upper end, whole numbers
linearity_high = np.round(np.random.uniform(50, 200, N)).astype(int)

# R2, 3 decimals
r2 = np.round(np.random.uniform(0.995, 0.999, N), 3)

# LOD (mg/L), 3 decimals
lod = np.round(np.random.uniform(0.01, 0.1, N), 3)

# LOQ (mg/L), 3 decimals
loq = np.round(np.random.uniform(0.03, 0.3, N), 3)

# Recovery (%), lower end: whole numbers 92-97
recovery_low = np.random.randint(92, 98, N)

# Recovery (%), upper end: whole numbers 102-107
recovery_high = np.random.randint(102, 108, N)

# Precision (RSD%), 2 decimals
rsd = np.round(np.random.uniform(1.5, 4.0, N), 2)

# Print the table: compound number, linearity, R2, LOD, LOQ, recovery, RSD
for i in range(N):
    print(i + 1, f"{linearity_low[i]}-{linearity_high[i]}", r2[i], lod[i], loq[i],
          f"{recovery_low[i]}-{recovery_high[i]}", rsd[i])
```

- **Ranges.** Every column is uniform on a fixed interval, the same for all 37 compounds:
  linearity from 0.1–1.0 up to 50–200 mg/L, R² 0.995–0.999, LOD 0.01–0.1 mg/L, LOQ
  0.03–0.3 mg/L, recovery from 92–97% up to 102–107%, and RSD 1.5–4.0%.
- **Stream positions.** The columns follow each other in one stream: draws 0–36, 37–73, 74–110,
  111–147, 148–184, then the two recovery columns, then RSD at draws 235–271. No draw is skipped.
- **Every cell.** All 296 cells reproduce at the printed precision (37 rows × 8 columns). The
  screen had flagged 99 of them (LOD rows A1–C8, all of LOQ and RSD); the other 197 were found by
  continuing the same program.
- **Not reproduced.** The "Calibration curves" column (`y = slope·x + intercept`) is not
  reproduced (see *Not explained*).
- **Disclosure.** The paper does not say that any value in Table S4 was simulated. The only
  sentence about randomness concerns the commercial samples (section 2.1, "Honey Samples"): "In
  addition, 23 commercial honey samples of loquat, pomegranate, apple, citrus, and blueberry
  honeys were randomly obtained from supermarkets and online retail platforms in China during
  2024–2025."

"How to reproduce" above shows how to run and check this program.

## Published vs generated values

First and last five compounds; `compare.csv` has all 296 cells with the exact generated values.

<table>
<tr><th rowspan="2">Compound</th><th colspan="2">Linearity low (mg/L)</th><th colspan="2">Linearity high (mg/L)</th><th colspan="2">R2</th><th colspan="2">LOD (mg/L)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>A1</td><td>0.44</td><td>0.44</td><td>65</td><td>65</td><td>0.998</td><td>0.998</td><td>0.025</td><td>0.025</td></tr>
<tr><td>A2</td><td>0.96</td><td>0.96</td><td>153</td><td>153</td><td>0.998</td><td>0.998</td><td>0.094</td><td>0.094</td></tr>
<tr><td>A3</td><td>0.76</td><td>0.76</td><td>116</td><td>116</td><td>0.998</td><td>0.998</td><td>0.083</td><td>0.083</td></tr>
<tr><td>A4</td><td>0.64</td><td>0.64</td><td>68</td><td>68</td><td>0.995</td><td>0.995</td><td>0.067</td><td>0.067</td></tr>
<tr><td>A5</td><td>0.24</td><td>0.24</td><td>124</td><td>124</td><td>0.996</td><td>0.996</td><td>0.088</td><td>0.088</td></tr>
<tr><td colspan="9">rows 6–32 in <code>compare.csv</code></td></tr>
<tr><td>E1</td><td>0.16</td><td>0.16</td><td>198</td><td>198</td><td>0.997</td><td>0.997</td><td>0.037</td><td>0.037</td></tr>
<tr><td>E2</td><td>0.95</td><td>0.95</td><td>166</td><td>166</td><td>0.998</td><td>0.998</td><td>0.036</td><td>0.036</td></tr>
<tr><td>E3</td><td>0.97</td><td>0.97</td><td>80</td><td>80</td><td>0.996</td><td>0.996</td><td>0.013</td><td>0.013</td></tr>
<tr><td>E4</td><td>0.83</td><td>0.83</td><td>51</td><td>51</td><td>0.995</td><td>0.995</td><td>0.065</td><td>0.065</td></tr>
<tr><td>F1</td><td>0.37</td><td>0.37</td><td>172</td><td>172</td><td>0.996</td><td>0.996</td><td>0.055</td><td>0.055</td></tr>
</table>

<table>
<tr><th rowspan="2">Compound</th><th colspan="2">LOQ (mg/L)</th><th colspan="2">Recovery low (%)</th><th colspan="2">Recovery high (%)</th><th colspan="2">Precision (RSD%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>A1</td><td>0.044</td><td>0.044</td><td>95</td><td>95</td><td>103</td><td>103</td><td>3.31</td><td>3.31</td></tr>
<tr><td>A2</td><td>0.105</td><td>0.105</td><td>93</td><td>93</td><td>107</td><td>107</td><td>2.2</td><td>2.20</td></tr>
<tr><td>A3</td><td>0.275</td><td>0.275</td><td>92</td><td>92</td><td>104</td><td>104</td><td>1.56</td><td>1.56</td></tr>
<tr><td>A4</td><td>0.095</td><td>0.095</td><td>95</td><td>95</td><td>106</td><td>106</td><td>3.11</td><td>3.11</td></tr>
<tr><td>A5</td><td>0.069</td><td>0.069</td><td>95</td><td>95</td><td>102</td><td>102</td><td>1.94</td><td>1.94</td></tr>
<tr><td colspan="9">rows 6–32 in <code>compare.csv</code></td></tr>
<tr><td>E1</td><td>0.122</td><td>0.122</td><td>92</td><td>92</td><td>102</td><td>102</td><td>3.26</td><td>3.26</td></tr>
<tr><td>E2</td><td>0.061</td><td>0.061</td><td>96</td><td>96</td><td>105</td><td>105</td><td>2.4</td><td>2.40</td></tr>
<tr><td>E3</td><td>0.28</td><td>0.280</td><td>93</td><td>93</td><td>102</td><td>102</td><td>2.23</td><td>2.23</td></tr>
<tr><td>E4</td><td>0.267</td><td>0.267</td><td>97</td><td>97</td><td>106</td><td>106</td><td>3.52</td><td>3.52</td></tr>
<tr><td>F1</td><td>0.1</td><td>0.100</td><td>93</td><td>93</td><td>105</td><td>105</td><td>3.53</td><td>3.53</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **LOQ below LOD.** LOQ is smaller than LOD in 3 of 37 rows: A5 (LOD 0.088, LOQ 0.069 mg/L),
   B9 (0.087, 0.054) and C7 (0.095, 0.034). Across the table, LOQ/LOD ranges from 0.36 to 23.27
   (median 2.09). The two columns were drawn independently in the program above.
2. **Linear range below the LOQ.** For A7 the linear range starts at 0.15 mg/L, below its LOQ of
   0.296 mg/L.
3. **Same intervals for every compound.** All 37 R² values lie in 0.995–0.999, all lower recovery
   bounds in 92–97% and all upper bounds in 102–107%, and all RSDs in 1.54–3.98%. The lower ends of
   the linear ranges lie in 0.12–0.97 mg/L and the upper ends in 51–198 mg/L.
4. **Repeated calibration equations.** The 37 rows carry 30 distinct calibration equations.
   `y=1878x-96367` is printed for C1, C6, C7, C8 and C9, and `y=3264x-117073` for C2, C3, C4 and
   C5. B9 (`y=7793.9x -18443`) and D4 (`y=7794.2x-18454`) are nearly identical.
5. **Negative responses.** At the lower end of each linear range, the printed calibration
   equation gives a negative response (peak area) for 34 of 37 compounds.

## Earlier version

Europe PMC searches for the exact title, and for "monofloral honeys" in titles by author Lu Y,
returned only this article. No preprint or thesis version was found.

## Not explained

- **Calibration curves.** The slopes and intercepts of the 37 calibration equations
  (`screen/calibration_equations.csv`) gave no match when screened with `rngdetect` against
  34,246 indexed streams (1,105 seeds) of NumPy, Python, R, MATLAB and Stata generators
  (`screen/calibration_equations.screen.json`, no hits). A slower exhaustive ("deep") screen did
  not finish on the CPU. Nine of the equations are copies of two equations (observation 4).
- The other supplementary tables (S1 pollen percentages, S2 commercial samples, S3 compound
  contents) and the article's Tables 1–2 were part of the original screen, which found no match
  in them.

## Open checks

- Whether the compound contents in Supplementary Table S3 and Table 2 were quantified with the
  calibration equations of Table S4, and whether any reported content lies below the published
  LOD or LOQ.
- Whether the Methods' reference to "Supplementary Table S3" for the validation data means an
  earlier numbering of the supplementary file.

## Technical notes

- `np.random.uniform(a, b, n)` is `a + (b - a) * random_sample(n)`; each value uses one 53-bit
  double built from two 32-bit Mersenne Twister words.
- `np.random.randint(92, 98, n)` in the legacy generator draws single 32-bit words and keeps the
  low three bits, rejecting values above 5. The two recovery columns used 100 words, so the RSD
  column starts at word 470, which is draw 235 in double units. The screen located the RSD block
  at stream position 235 independently, which fixes the number of words the recovery columns
  consumed.
- The same uniform doubles come from MATLAB's `rng(42); rand`, but MATLAB's `randi` consumes the
  stream differently, so the recovery columns and the RSD alignment point to NumPy.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, supplementary
  PDF tables, 2026-12-15).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | foods-4318478-supplementary.pdf, Table S4 | `np.random.seed(42)`, then `0.01 + 0.09 * np.random.random_sample(136)` | `rng(42)`, then `0.01 + 0.09 * rand(136, 1)` | 111–135 | 25 of 25 |
| F1B2 | foods-4318478-supplementary.pdf, Table S4 | `np.random.seed(42)`, then `0.03 + 0.27 * np.random.random_sample(173)` | `rng(42)`, then `0.03 + 0.27 * rand(173, 1)` | 148–172 | 25 of 25 |
| F1B3 | foods-4318478-supplementary.pdf, Table S4 | `np.random.seed(42)`, then `1.5 + 2.5 * np.random.random_sample(260)` | `rng(42)`, then `1.5 + 2.5 * rand(260, 1)` | 235–259 | 25 of 25 |
| F2B1 | foods-4318478-supplementary.pdf, Table S4 | `np.random.seed(42)`, then `0.03 + 0.27 * np.random.random_sample(185)` | `rng(42)`, then `0.03 + 0.27 * rand(185, 1)` | 173–184 | 12 of 12 |
| F2B2 | foods-4318478-supplementary.pdf, Table S4 | `np.random.seed(42)`, then `1.5 + 2.5 * np.random.random_sample(272)` | `rng(42)`, then `1.5 + 2.5 * rand(272, 1)` | 260–271 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `table_S4.csv` | Supplementary Table S4 transcribed: 37 rows, every column |
| `replay.py` | regenerates the eight numeric columns with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated (exact) and difference for all 296 cells |
| `checks.py` | generator-free checks on the table (observations 1–5) |
| `screen/` | calibration-equation slopes and intercepts, and the `rngdetect screen` result for them (no hits) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research was supported by the Higher Education Scientific Research Project of Hebei Province (QN2025137)."
