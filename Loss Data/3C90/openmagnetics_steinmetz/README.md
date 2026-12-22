# 3C90: Steinmetz-fit core loss (OpenMagnetics coefficients)

`make_3C90_Pv_from_steinmetz.py` reads Ferroxcube 3C90 from
`sources/openmagnetics/data/core_materials.ndjson` (upstream commit `bb8391e`), picks the
Steinmetz range containing 100 kHz (50.02-150 kHz) and writes
`3C90_Pv_vs_B_100kHz_100C_steinmetz.csv` (f_Hz, T_C, B_T, Pv_W_per_m3).

Model: Pv = k · f^α · B^β · (ct0 − ct1·T + ct2·T²), SI units.
Coefficients: k = 2.4779, α = 1.53436, β = 3.03395, ct0 = 1.48823, ct1 = 0.022430,
ct2 = 1.16045e-4; temperature factor at 100 °C = 0.4056.

Command: `python3 make_3C90_Pv_from_steinmetz.py` (needs numpy).
