# 3C90 B-P: core loss vs peak flux density at 100 kHz, 100 °C

![3C90 B-P curve at 100 kHz, 100 °C](3C90_BP_100kHz_100C.png)

| File | Contents |
|---|---|
| `3C90_BP_100kHz_100C.tab` | B in T, Pv in kW/m³, tab separated, no header, 12 points (0.05-0.30 T) |
| `3C90_BP_100kHz_100C.png` | Log-log plot (above), B on the x axis |
| `make_bp_curve_3C90_100kHz.py` | Rebuilds both from `Loss Data/3C90/openmagnetics_steinmetz/3C90_Pv_vs_B_100kHz_100C_steinmetz.csv` (needs numpy, matplotlib) |

| B (T) | Pv (kW/m³) |
|---|---|
| 0.0959 | 38.5 |
| 0.1564 | 169.5 |
| 0.2166 | 455.4 |
| 0.2549 | 746.5 |

Slope: Pv ∝ B^3.03 at 100 kHz.

Source: **fitted, not digitized.** OpenMagnetics MAS Steinmetz coefficients for 3C90
(range 50-150 kHz: k = 2.478, α = 1.534, β = 3.034, temperature factor 0.406 at 100 °C),
evaluated on a B grid; see [`Loss Data/3C90/`](../../../Loss%20Data/3C90/). Unlike 3C95,
no datasheet Pv-B figure was extracted, because the Ferroxcube site was not reachable
from the build machine.

Limits:
- A smooth power law: it will not show the curvature of the real datasheet lines.
- Use it within 0.05-0.30 T; the loop tip at 100 °C is 0.353 T.
- Replace with a datasheet extraction (as for 3C95) before quoting absolute core-loss numbers.
