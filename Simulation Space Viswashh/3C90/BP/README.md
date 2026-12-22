# 3C90 B-P: core loss vs peak flux density at 100 kHz, 100 °C

![3C90 B-P curve at 100 kHz, 100 °C](3C90_BP_100kHz_100C.png)

| File | Contents |
|---|---|
| `3C90_BP_100kHz_100C.tab` | B in T, Pv in kW/m³, tab separated, no header, 10 points (0.063-0.263 T) |
| `3C90_BP_100kHz_100C.png` | Log-log plot (above), B on the x axis |
| `make_bp_curve_3C90_100kHz.py` | Rebuilds both from `Loss Data/3C90/openmagnetics_extraction/3C90_Pv_vs_B_100C.csv` (needs numpy, matplotlib) |

| B (T) | Pv (kW/m³) |
|---|---|
| 0.10 | 71.6 |
| 0.15 | 218.0 |
| 0.20 | 480.7 |
| 0.25 | 887.6 |

Slope: Pv ∝ B^2.75 at 100 kHz.

Source: datasheet Fig. 6 (2008 Sep 01 edition), extracted with the OpenMagnetics script;
see [`Loss Data/3C90/`](../../../Loss%20Data/3C90/).

Checks:
- Against the datasheet's own Pv-vs-T figure (Fig. 7) at 100 °C: 100 kHz/0.1 T 72 vs 67,
  100 kHz/0.2 T 481 vs 466 kW/m³ (within 7%); spec table: ≤ 80 at 0.1 T, ≈ 450 at 0.2 T.
- The earlier OpenMagnetics Steinmetz fit read 21-39% lower than this figure; it is kept
  only for reference in `Loss Data/3C90/openmagnetics_steinmetz/`.

Limits:
- The datasheet draws this figure only at 100 °C.
- Use it within 0.063-0.263 T; outside that range is extrapolation.
