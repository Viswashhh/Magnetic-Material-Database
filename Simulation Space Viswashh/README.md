# Simulation Space Viswashh

Working space for processed material data used in FEM simulations (Ansys Maxwell).
Everything here is derived from the unmodified source data in `sources/`. Each
material folder has the script that produced its files, so results can be rebuilt
and traced to the source data version.

Units everywhere: H in A/m, B in T. Curve files are tab separated, two columns
(H, B), no header, starting at (0, 0).

## 3C95 (Ferroxcube, MnZn ferrite)

| File | Contents |
|---|---|
| `3C95/3C95_virgin_curve_100C.tab` | Virgin (initial) magnetization curve at 100 °C, 68 points, (0, 0) to the loop tip at 246.585 A/m, 0.40161 T |
| `3C95/3C95_virgin_curve_100C.png` | The curve plotted over the datasheet B-H loop |
| `3C95/3C95_virgin_curve_100C.html` | Interactive plot: **[open on GitHub Pages](https://viswashhh.github.io/Magnetic-Material-Database/Simulation%20Space%20Viswashh/3C95/3C95_virgin_curve_100C.html)** |
| `3C95/make_virgin_curve_3C95_100C.py` | Rebuilds the .tab, .png and .html from `sources/openmagnetics` (needs numpy, matplotlib) |

Source: OpenMagnetics MAS, `bhCycle` of Ferroxcube 3C95 at 100 °C (digitized from the
Ferroxcube datasheet), upstream commit `bb8391e`.

How the curve is built:
- Up to about 0.05 T it follows the datasheet initial permeability at 100 °C (µi ≈ 3300).
- Between 0.05 and 0.36 T it blends into the midline of the B-H loop and is kept inside
  the loop (never to the right of the rising branch).
- Above 0.36 T it follows the loop midline into saturation.

Notes:
- The low-field start and the knee/saturation come from datasheet data; the middle
  section is an estimate, since the datasheet publishes no virgin curve.
- The curve ends at 247 A/m. Beyond that Maxwell extrapolates by itself; add a
  saturation tail (datasheet: 0.41 T at 1200 A/m, 100 °C) if the core is driven harder.
- Real cores vary by about ±20% in permeability from batch to batch.
