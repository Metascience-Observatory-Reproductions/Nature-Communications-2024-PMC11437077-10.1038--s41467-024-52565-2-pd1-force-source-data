# Reproducing data in "Mechanical force regulates ligand binding and function of PD-1" with a random number generator

**Summary**

- 1,350 of the 2,312 numeric cells on six sheets of the paper's Source Data workbook (Fig. 2c, 3c, 3d, 6i, 6j and S3b) are reproduced at their printed precision (7 significant digits) by MATLAB's default random stream (`rng(0)`; `randn`, one stream of 16,000 values). Fig. 6i and 6j are identical sheets, so 1,178 of those cells are distinct.
- The recipe is 33 column blocks. Each block is a run of consecutive `randn` values (starting at stream positions such as 1000, 8000, 13099) turned into `A + B*z`, with whole-number `A` and `B`, reflected at zero, rounded to whole numbers and divided by 85.207153. Sheet Fig3d holds the same kind of blocks without the rounding and division.
- The paper presents the sheets as its Source Data ("Source data are provided with this paper."). It does not say the values were simulated or randomly generated, and it says the statistics were calculated with "Matlab 2020a" among other programs.
- Every column starts with rows that do not reproduce (962 cells in all). On Fig3d the first rows are printed with one decimal and the rows that reproduce with seven digits.
- The Fig. S3b "B16F10 media" columns are copies of the lower parts of the Fig. 2c columns.

## Paper

Kaitao Li, Paul Cardenas-Lizana, Jintian Lyu, Anna V. Kellner, Menglan Li, Peiwen Cong, Valencia E. Watson, Zhou Yuan, Eunseon Ahn, Larissa Doudy, Zhenhai Li, Khalid Salaita, Rafi Ahmed, Cheng Zhu. "Mechanical force regulates ligand binding and function of PD-1". *Nature Communications* 15, article 8339 (2024).
DOI: [10.1038/s41467-024-52565-2](https://doi.org/10.1038/s41467-024-52565-2). Europe PMC: [PMC11437077](https://europepmc.org/article/PMC/PMC11437077).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The values are in `41467_2024_52565_MOESM8_ESM.xlsx`, the paper's "Source data" supplementary file (one sheet per figure panel). Six sheets contain reproduced values:

- **Fig.2c**: cell spreading area, five conditions (bead BSA, PD-L1, PD-L2, with or without tetramer). Legend: "Quantification of cell spreading area for conditions in (B). n = 114, 111, 115, 116, and 114 cells pooled from 2 independent experiments."
- **Fig.3c and Fig3d**: spreading area (C) and Cy3b fluorescence (D) of OT1 T cells on tension probes. Legend: "Quantification of cell spreading area (C) and Cy3b fluorescence (D) for conditions in (B). n = 57, 59, 58, 57, 60, and 58 pooled from 1 in 3 independent experiments."
- **Fig.6i and Fig.6j**: Jurkat cells expressing PD-1 WT or mutants. Legend: "Quantification of cell spreading area (I) and tension signal (J) for conditions in (E). n = 59, 58, 59, and 59 cells from 1 in 2 independent experiments."
- **Fig.S3b**: the supplementary version of Fig. 2c, "Normal media" and "B16F10 media". The main text says: "This phenomenon was also observed when OT1 T cells were tested in B16F10 melanoma cell line conditioned media (Fig. S3)". The Supplementary Information legend is not in the article XML.

Data availability: "Data supporting the findings of this study are presented in the article and supplementary materials and are available from the corresponding authors upon request. Source data are provided with this paper." The Methods (Statistical analysis) say: "Statistics were calculated using Microsoft Excel 2016, GraphPad Prism v10, and Matlab 2020a." The article does not mention random, synthetic or simulated values for these figures; its "simulation" sentences are about molecular dynamics of PD-1 and PD-L2 (Fig. 5).

## Finding

The recipe, in MATLAB (default generator, `rng(0)` or a fresh session; the numbers come from the block table below):

```matlab
rng(0); z = randn(16000,1);
x = 9000 + 2600*z(8001:8040);              % Fig.2c column B rows 20-59 (stream positions 8000-8039, 0-based)
x = abs(x);                                % reflected at zero (at 1000 in one block)
value = round(x) / 85.207153;              % whole numbers, common scale; printed to 7 digits
```

- **Blocks.** 33 column blocks, 30 to 48 cells long, each a consecutive stretch of the stream with its own whole-number `A` (8926, 9000, 7482, ...) and `B` (3014, 2600, 3235, ...). Blocks start at 0, 1000, 3000, ..., 15000, or at 13099, 14099, 10147 and 9060 (see Technical notes).
- **Scale.** On every sheet except Fig3d the values are whole numbers divided by one constant, 85.207153 (supporting observation 1). Fig3d is unscaled.
- **Reflection.** Negative `A + B*z` appears as its absolute value (for example Fig.6i A29 = 15.44471 from -1315.9). One block, Fig.S3b column B, is reflected at 1000 instead of 0 (rows 19 and 51).
- **The paper does not say the values were simulated.** It describes them as source data for its figures.
- **Run** `python replay.py`; it prints `1350 of 1350 cells reproduced at the printed precision (7 significant digits)` and writes `compare.csv`. `replay.m` prints the same line in Octave or MATLAB.
- **The screen's own fit** matched most of these blocks only to within half a step of the whole-number scale (up to 0.006 in value), so it did not reproduce them at the printed precision. The whole-number and scale step, found here, does.

The 33 blocks (sheet, column, rows, stream positions, `A`, `B`, lower bound, scaled or not) are listed in `blocks.csv` and in `replay.py`. Per sheet: Fig.2c 8 blocks (297 cells), Fig.3c 4 (168), Fig3d 4 (171), Fig.6i 4 (172), Fig.6j 4 (172), Fig.S3b 9 (370).

## Published vs generated values

Five rows from four blocks (all 1,350 cells are in `compare.csv`). Fig.6i A29 and Fig.S3b B19 and B51 are the reflected cells.

<table>
<thead><tr><th rowspan="2">sheet, column</th><th rowspan="2">cell</th><th rowspan="2">stream position</th><th colspan="2">value</th></tr><tr><th>published</th><th>generated, 7 digits</th></tr></thead><tbody>
<tr><td>Fig.2c B (bead BSA, tetramer -)</td><td>B20</td><td>8000</td><td>85.93175</td><td>85.93175</td></tr>
<tr><td></td><td>B21</td><td>8001</td><td>96.79938</td><td>96.79938</td></tr>
<tr><td></td><td>B22</td><td>8002</td><td>136.1505</td><td>136.1505</td></tr>
<tr><td></td><td>B58</td><td>8038</td><td>83.24418</td><td>83.24418</td></tr>
<tr><td></td><td>B59</td><td>8039</td><td>153.8251</td><td>153.8251</td></tr>
<tr><td>Fig.6i A (WT)</td><td>A17</td><td>1000</td><td>181.1468</td><td>181.1468</td></tr>
<tr><td></td><td>A18</td><td>1001</td><td>99.62779</td><td>99.62779</td></tr>
<tr><td></td><td>A29</td><td>1012</td><td>15.44471</td><td>15.44471</td></tr>
<tr><td></td><td>A59</td><td>1042</td><td>118.0887</td><td>118.0887</td></tr>
<tr><td></td><td>A60</td><td>1043</td><td>88.76015</td><td>88.76015</td></tr>
<tr><td>Fig.S3b B (Normal media: BSA, tetramer -)</td><td>B17</td><td>0</td><td>167.4507</td><td>167.4507</td></tr>
<tr><td></td><td>B18</td><td>1</td><td>242.2097</td><td>242.2097</td></tr>
<tr><td></td><td>B19</td><td>2</td><td>17.29902</td><td>17.29902</td></tr>
<tr><td></td><td>B51</td><td>34</td><td>56.82622</td><td>56.82622</td></tr>
<tr><td></td><td>B61</td><td>44</td><td>86.5655</td><td>86.5655</td></tr>
<tr><td>Fig3d E (4pN PD-L2)</td><td>E14</td><td>14000</td><td>15072.22</td><td>15072.22</td></tr>
<tr><td></td><td>E15</td><td>14001</td><td>6680.663</td><td>6680.663</td></tr>
<tr><td></td><td>E16</td><td>14002</td><td>8923.094</td><td>8923.094</td></tr>
<tr><td></td><td>E58</td><td>14044</td><td>12350.07</td><td>12350.07</td></tr>
<tr><td></td><td>E59</td><td>14045</td><td>10568.14</td><td>10568.14</td></tr>
</tbody></table>

## Supporting observations (`python checks.py`)

1. **One scale.** 1,963 of 1,963 cells on Fig.2c, 3c, 6i, 6j and S3b equal a whole number (1 to 29,708) divided by 85.207153; the possible constants lie in [85.2071529, 85.2071530]. Only 24 of 349 cells on Fig3d fit that scale. This includes cells that do not reproduce.
2. **Legend n.** Fig.3c, Fig3d, Fig.6i and Fig.6j have exactly the legend's number of cells per column. Fig.2c does not: the columns hold 108, 118, 112, 117 and 119 values, the legend gives 114, 111, 115, 116 and 114.
3. **Fig.6i = Fig.6j.** All 235 values are identical, although the legend describes I as cell spreading area and J as tension signal.
4. **Fig.S3b copies Fig.2c.** The five "B16F10 media" columns (51, 60, 57, 60 and 59 values) occur completely in Fig.2c columns B to F, 56, 57, 54, 56 and 59 rows lower. The "Normal media" columns share no values with Fig.2c.
5. **Repeated values.** Fig.2c has 4 values repeated inside a column (e.g. B36 = B38 = 94.18223), Fig.3c has 1, and Fig.S3b column C rows 50-52 repeat rows 47-49 (109.7913, 194.9132, 53.65747). Fig.S3b B62 (119.8021) also appears at Fig.2c C99.
6. **Fig3d precision.** Rows 3-12 of every column have at most one decimal; the reproduced blocks start in the rows where seven-digit values begin (D 31, E 14, F 16, G 13). Columns B and C also have seven-digit values from row 16 and have no block here.
7. **Not reproduced:** 962 cells (list by column in the output).
8. **The published p-values come from these cells (`figure_pvalues.py`).** All 21 p-values printed on Figs. 2C, 3C, 3D and 6I are recovered from the sheets with the two-tailed Mann–Whitney U test named in the legends. Eight are printed as exact numbers; the six of those whose groups contain reproduced cells are not recovered without these cells. Of the comparisons printed as <0.0001, all stay below 0.001 without the reproduced cells except WT vs the second box of Fig. 6I (p = 0.086 with 15 and 16 cells left).

| sheet | comparison | printed p | all cells (n) | without generated cells (n) |
|---|---|---|---|---|
| Fig.2c | BSA vs PD-L1 bead | <0.0001 | 2.4e-06 (108, 118) | 2.8e-05 (34, 72) |
| Fig.2c | BSA vs soluble PD-L1 | 0.0188 | 0.0188 (108, 112) | 0.3602 (34, 37) |
| Fig.2c | BSA vs PD-L2 bead | <0.0001 | 1.0e-19 (108, 117) | 1.1e-09 (34, 46) |
| Fig.2c | BSA vs soluble PD-L2 | 0.0047 | 0.0047 (108, 119) | 0.0108 (34, 88) |
| Fig.2c | PD-L1 bead vs soluble | <0.0001 | 1.2e-10 (118, 112) | 1.5e-06 (72, 37) |
| Fig.2c | PD-L2 bead vs soluble | <0.0001 | 5.7e-13 (117, 119) | 5.0e-09 (46, 88) |
| Fig.3c | PD-L1 vs PD-L2, 12 pN | 0.1754 | 0.1754 (57, 59) | 0.1754 (57, 59) |
| Fig.3c | PD-L1 vs PD-L2, 4.7 pN | 0.4342 | 0.4342 (58, 57) | 0.7055 (28, 11) |
| Fig.3c | PD-L1, 12 vs 4.7 pN | 0.4575 | 0.4575 (57, 58) | 0.5120 (57, 28) |
| Fig.3c | PD-L2, 12 vs 4.7 pN | 0.7248 | 0.7248 (59, 57) | 0.8113 (59, 11) |
| Fig.3c | PD-L1, 4.7 pN vs 4.7 pN F1/2 | <0.0001 | 8.5e-12 (58, 60) | 1.6e-05 (28, 13) |
| Fig.3c | PD-L2, 4.7 pN vs 4.7 pN F1/2 | <0.0001 | 4.9e-14 (57, 58) | 0.0007 (11, 13) |
| Fig3d | PD-L1 vs PD-L2, 12 pN | 0.0021 | 0.0021 (57, 59) | 0.0021 (57, 59) |
| Fig3d | PD-L1 vs PD-L2, 4.7 pN | <0.0001 | 2.8e-18 (58, 57) | 2.2e-05 (28, 11) |
| Fig3d | PD-L1, 12 vs 4.7 pN | 0.5678 | 0.5678 (57, 58) | 0.8489 (57, 28) |
| Fig3d | PD-L2, 12 vs 4.7 pN | <0.0001 | 8.0e-26 (59, 57) | 2.5e-10 (59, 11) |
| Fig3d | PD-L1, 4.7 pN vs 4.7 pN F1/2 | <0.0001 | 1.0e-15 (58, 60) | 1.3e-05 (28, 13) |
| Fig3d | PD-L2, 4.7 pN vs 4.7 pN F1/2 | <0.0001 | 7.9e-31 (57, 58) | 1.1e-05 (11, 10) |
| Fig.6i | WT vs box 2 (plot: K131A, sheet: A132K) | <0.0001 | 1.5e-06 (59, 58) | 0.0856 (15, 16) |
| Fig.6i | WT vs L128A/K131A | <0.0001 | 7.7e-12 (59, 59) | 0.0004 (15, 16) |
| Fig.6i | WT vs box 4 (plot: A132K, sheet: K131A) | <0.0001 | 8.2e-16 (59, 59) | 1.8e-05 (15, 16) |

   Exact test conditional on ties, except Fig. 2C: its groups have more than 100 cells and the printed values are those of the normal approximation (the exact test gives 0.0186 and 0.0045).
9. **Labels in Fig. 6I.** The published plot draws the sheet's columns in order, but labels the second box K131A and the fourth A132K, where the sheet heads those columns A132K and K131A.

## Not explained

- **The first rows of every column and some tails** (962 cells): Fig.2c B 3-19, 60-72, 107-110, C 3-74, D 3-26 and 58-70, E 3-28 and 60-79, F 3-31 and 63-121; Fig.3c and Fig3d columns B and C entirely and the rows above each block; Fig.6i and 6j rows 2-16 or 17; Fig.S3b rows 4 to 15-23 of each column, the whole of column K, and C 50-55, B62, G 51-54. They are whole numbers on the same scale (except Fig3d), so they may be real measurements or other generated values.
- **Other streams.** Windows of the 16,000-value stream, with and without reflection, do not match these rows (`screen/`). `rngdetect screen --gpu --deep` on the 35 unreproduced runs of 8 or more cells (64 sequences) found no match with any indexed generator and seed (`screen/out/`).
- **Block starts.** Most blocks begin at multiples of 1000; four begin at 13099, 14099, 10147 and 9060. Why is unknown.
- **The scale 85.207153** and the values of `A` and `B` have no explanation in the paper.
- **Fig3d columns B and C** (rows 16-59) have long decimals like the reproduced columns but match no tested stream.

## Open checks

- Run `replay.m` in MATLAB: it recomputes `randn` and checks the exported values.
- The published Fig. 6J plots values up to about 2 × 10^5, which are not on its sheet (the sheet repeats Fig.6i), so Fig. 6J was not compared. The published Fig. S3b was not compared either.
- The Supplementary Information legend of Fig. S3 was not read.
- A bioRxiv preprint of the paper exists (PMC10462004); it and any thesis by the authors were not compared.
- Stream positions beyond 16,000 were not tested; shorter unreproduced runs (under 8 cells) were not screened.

## Technical notes

- `rng(0)` is MATLAB's default stream, the Mersenne Twister with seed 5489. `randn` is a ziggurat transform of its doubles. It has no NumPy or Octave equivalent, so `matlab_randn_seed0.csv` holds the first 16,000 values of `rng(0); randn(16000,1)`, exported from MATLAB R2026b (Update 1); the first five are 0.5377, 1.8339, -2.2588, 0.8622 and 0.3188.
- Stream positions in the tables are 0-based; MATLAB indexes `z` from 1.
- The same stream positions are used with different `A` and `B` on different sheets, for example positions 1000-1033 in Fig.2c column B and Fig.S3b column G (shared values), and 1000-1043 in Fig.6i column A.
- A printed value is the seven-significant-digit form of the generated one (`%.7g`); `diff` in `compare.csv` is the remaining difference.
- Fig.2c column D's second block (15000-15043) and Fig.3c column E (15000-15045) share positions with different `A` and `B`.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors were emailed on 16 December 2026. The journal has not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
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
| F1B1 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'PD-L1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 13099–13144 | — of 46 |
| F1B2 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 15000–15043 | — of 44 |
| F1B3 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 8000–8039 | — of 40 |
| F1B4 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 14099–14138 | — of 40 |
| F1B5 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1000–1033 | — of 34 |
| F1B6 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4000–4030 | — of 31 |
| F1B7 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5000–5030 | — of 31 |
| F1B8 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.2c], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 7000–7030 | — of 31 |
| F2B1 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.3c], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 15000–15045 | — of 45 |
| F2B2 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.3c], column '4pN' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 13000–13029 | — of 29 |
| F2B3 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.3c], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 11011–11030 | — of 19 |
| F2B4 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.3c], column '4pN' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 9002–9017 | — of 15 |
| F2B5 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.3c], column '4pN' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 9022–9033 | — of 12 |
| F2B6 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.3c], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 11001–11009 | — of 9 |
| F3B1 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6i], column 'WT' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1000–1043 | — of 43 |
| F3B2 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6i], column 'L128A/ K131A' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5000–5042 | — of 43 |
| F3B3 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6i], column 'K131A' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 7000–7042 | — of 43 |
| F3B4 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6i], column 'A132K' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3000–3041 | — of 42 |
| F4B1 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6j], column 'WT' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1000–1043 | — of 43 |
| F4B2 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6j], column 'L128A/ K131A' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5000–5042 | — of 43 |
| F4B3 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6j], column 'K131A' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 7000–7042 | — of 43 |
| F4B4 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.6j], column 'A132K' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3000–3041 | — of 42 |
| F5B1 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 11000–11047 | — of 48 |
| F5B2 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'PD-L1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 13099–13144 | — of 46 |
| F5B3 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 15000–15043 | — of 44 |
| F5B4 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'BSA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 12000–12042 | — of 43 |
| F5B5 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 14099–14138 | — of 40 |
| F5B6 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 10147–10185 | — of 39 |
| F5B7 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'B16F10 media' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1000–1033 | — of 34 |
| F5B8 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'Normal media' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–33 | — of 33 |
| F5B9 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'PD-L1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 9077–9090 | — of 14 |
| F5B10 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'Normal media' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 35–44 | — of 10 |
| F5B11 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig.S3b], column 'PD-L1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 9060–9069 | — of 10 |
| F6B1 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig3d], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 14000–14045 | — of 46 |
| F6B2 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig3d], column '4pN' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 12000–12019 | — of 20 |
| F6B3 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig3d], column 'PD-L2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 10018–10035 | — of 18 |
| F6B4 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig3d], column '4pN' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 8011–8024 | — of 14 |
| F6B5 | 41467_2024_52565_MOESM8_ESM.xlsx [Fig3d], column '4pN' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 8035–8045 | — of 11 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PMC11437077-pd1-force-source-data.csv` | every numeric cell of the six sheets, with the sheet's header cells |
| `matlab_randn_seed0.csv` | first 16,000 values of MATLAB `rng(0); randn(16000,1)` |
| `replay.py` | regenerates the 1,350 cells (NumPy-free, standard library) and compares them; writes `compare.csv` |
| `replay.m` | the same recipe for MATLAB or GNU Octave |
| `checks.py` | supporting observations 1 to 7 |
| `figure_pvalues.py` | the p-values printed on Figs. 2C, 3C, 3D and 6I, recalculated with and without the reproduced cells |
| `compare.csv` | published, generated and diff for every reproduced cell |
| `blocks.csv` | the 33 blocks with their parameters |
| `screen/` | `rngdetect screen` input and output for the runs that do not reproduce |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python figure_pvalues.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "The MD simulations were supported by an NSF award (MCA08X014) in advanced computing infrastructure for U.S. and performed in the Extreme Science and Engineering Discovery Environment (XSEDE). This work was supported by NIH grants R01CA243486 (to C.Z.), U01CA250040 (to C.Z. and R.A.), U01CA250040S2 (to C.Z. and V.E.W.), RM1GM145394 (to K.S.) and NIH NCI F31 grant F31CA243502 (A.V.K)."
