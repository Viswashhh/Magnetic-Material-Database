# 3C90 B-H: virgin curve at 100 °C

**[Open the interactive plot](https://viswashhh.github.io/Magnetic-Material-Database/Simulation%20Space%20Viswashh/3C90/BH/3C90_virgin_curve_100C.html)**:
hover for H, B and µr at each point, probe the curve at any H or B, switch the H axis
to log, and see relative permeability along the curve.

![3C90 virgin B-H curve at 100 °C](3C90_virgin_curve_100C.png)

| File | Contents |
|---|---|
| `3C90_virgin_curve_100C.tab` | The curve for Maxwell: H in A/m, B in T, tab separated, no header, 63 points |
| `3C90_virgin_curve_100C.png` | Static plot (above) |
| `3C90_virgin_curve_100C.html` | Interactive plot, served by GitHub Pages ([link](https://viswashhh.github.io/Magnetic-Material-Database/Simulation%20Space%20Viswashh/3C90/BH/3C90_virgin_curve_100C.html)) |
| `make_virgin_curve_3C90_100C.py` | Rebuilds all three files from `sources/openmagnetics` (needs numpy, matplotlib) |
| `page_template.html.tmpl` | Page layout the script fills with the data |

Source: OpenMagnetics MAS, `bhCycle` of Ferroxcube 3C90 at 100 °C (digitized from the
Ferroxcube datasheet) and `permeability.initial` at 100 °C, upstream commit `bb8391e`.
Same method as [3C95](../../3C95/BH/).

How the curve is built:
- Up to about 0.05 T it follows the initial permeability at 100 °C (µi ≈ 3963,
  Ferroxcube measurement at 10 kHz, 0.1 mT, as stored in OpenMagnetics).
- Between 0.05 and 0.318 T it blends into the midline of the B-H loop and is kept inside
  the loop (never to the right of the rising branch).
- Above 0.318 T it follows the loop midline into saturation, ending at the loop tip
  (236.801 A/m, 0.35339 T).

Checks: µr at the first point ≈ 3970 (matches µi); peak µr ≈ 5650 at 0.21 T, 29 A/m;
loop tip 0.353 T against datasheet saturation 0.38 T at 1200 A/m (100 °C).

Limits:
- The low-field start and the knee/saturation come from datasheet data; the middle
  section is an estimate, since the datasheet publishes no virgin curve.
- The curve ends at 237 A/m. Beyond that Maxwell extrapolates by itself; add a
  saturation tail (datasheet: 0.38 T at 1200 A/m, 100 °C) if the core is driven harder.
- Real cores vary by about ±20% in permeability from batch to batch.
