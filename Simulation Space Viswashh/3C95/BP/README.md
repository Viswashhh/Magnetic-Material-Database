# 3C95 B-P: core loss vs peak flux density at 100 kHz, 100 °C

![3C95 B-P curve at 100 kHz, 100 °C](3C95_BP_100kHz_100C.png)

| File | Contents |
|---|---|
| `3C95_BP_100kHz_100C.tab` | B in T, Pv in kW/m³, tab separated, no header, 10 points (0.069-0.291 T) |
| `3C95_BP_100kHz_100C.png` | Log-log plot (above), B on the x axis |
| `make_bp_curve_3C95_100kHz.py` | Rebuilds both from `Loss Data/3C95/openmagnetics_extraction/3C95_Pv_vs_B_100C.csv` (needs numpy, matplotlib) |

| B (T) | Pv (kW/m³) |
|---|---|
| 0.10 | 42.9 |
| 0.15 | 137.5 |
| 0.20 | 314.0 |
| 0.25 | 596.0 |

Slope: Pv ∝ B^2.87 at 100 kHz.

Source: datasheet Fig. 4 (2015-10-02 edition), extracted with the OpenMagnetics script
(trial 1). The independent Paderborn digitization agrees within 2%; see
[`Loss Data/3C95/`](../../../Loss%20Data/3C95/).

Limits:
- The datasheet draws this figure only at 100 °C.
- Use it within 0.069-0.291 T; outside that range is extrapolation.
- Below about 0.15 T it may read high: the datasheet's Pv-vs-T figure gives about
  31 kW/m³ at 0.1 T and 100 °C, against 43 here. At 0.2 T the two agree (307 vs 314).
