# 3C90 (Ferroxcube, MnZn ferrite)

| Folder | Work | Main file |
|---|---|---|
| [`BH/`](BH/) | Virgin B-H curve at 100 °C for Maxwell ([interactive plot](https://viswashhh.github.io/Magnetic-Material-Database/Simulation%20Space%20Viswashh/3C90/BH/3C90_virgin_curve_100C.html)) | `3C90_virgin_curve_100C.tab` (H in A/m, B in T) |
| [`BP/`](BP/) | Core loss vs peak flux density at 100 kHz, 100 °C (datasheet Fig. 6) | `3C90_BP_100kHz_100C.tab` (B in T, Pv in kW/m³) |

<p>
<img src="BH/3C90_virgin_curve_100C.png" alt="3C90 virgin B-H curve" width="49%">
<img src="BP/3C90_BP_100kHz_100C.png" alt="3C90 B-P curve" width="49%">
</p>

Each folder has the script that rebuilds its files from the source data in this
repository (`sources/openmagnetics` for B-H, `Loss Data/3C90` for B-P).
