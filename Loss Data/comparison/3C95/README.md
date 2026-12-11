# 3C95 loss data: trial 1 vs trial 2

| | Source | Files |
|---|---|---|
| Trial 1 | OpenMagnetics extraction script run on the Ferroxcube 3C95 datasheet (2015-10-02 edition) | `../../openmagnetics_extraction/output/3C95/` |
| Trial 2 | Paderborn University digitization of the same datasheet figures | `../../paderborn/datasheet_curves/3C95/` |

Run `python3 compare_3C95.py` (numpy, matplotlib) to rebuild `comparison_3C95.csv` and the plot.
Difference = trial 2 / trial 1 − 1, on a common grid inside the range both cover.

![3C95 loss, trial 1 vs trial 2](3C95_loss_trial1_vs_trial2.png)

## Result: the two agree within 2%

| Figure | Curve | Range compared | Mean difference | Largest difference |
|---|---|---|---|---|
| Fig. 4, Pv vs B at 100 °C | 100 kHz | 0.070-0.291 T | −0.8% | 1.9% |
| | 200 kHz | 0.044-0.199 T | −0.8% | 2.0% |
| | 400 kHz | 0.026-0.101 T | −0.4% | 1.6% |
| Fig. 5, Pv vs T | 100 kHz, 0.2 T | 0.8-120.0 °C | +0.1% | 0.6% |
| | 200 kHz, 0.1 T | 1.0-119.6 °C | +0.1% | 0.8% |
| | 400 kHz, 0.05 T | 1.0-119.6 °C | +0.1% | 1.4% |
| | 100 kHz, 0.1 T | 1.2-118.9 °C | +0.1% | 1.4% |

Log-log slope of the Pv-B lines (the Steinmetz β): 2.872 / 2.875 at 100 kHz,
2.865 / 2.869 at 200 kHz, 2.434 / 2.438 at 400 kHz (trial 1 / trial 2).

## Observations

- Reading error of either method is about 1-2%, far below the ±25% or so that real cores
  vary from datasheet values.
- The datasheet's two figures disagree with each other at 100 °C. Fig. 4 vs Fig. 5:
  100 kHz/0.2 T 314 vs 307 kW/m³ (+2%), 200 kHz/0.1 T 149 vs 133 (+12%),
  400 kHz/0.05 T 119 vs 103 (+16%), 100 kHz/0.1 T 43 vs 31 (+37%).
  This is a datasheet property, not an extraction error: both trials show it.
- No 3C95 loss data exists below 100 kHz in this datasheet.
