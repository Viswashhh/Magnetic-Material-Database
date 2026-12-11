# 3C95: Paderborn loss curves

Datasheet core-loss curves for Ferroxcube 3C95, digitized by Paderborn University, Department of
Power Electronics and Electrical Drives (LEA): https://github.com/upb-lea/materialdatabase
(commit `04fff8e`, 2026-08-27; details in `SOURCE.json`). Copied **unmodified** from
`materialdatabase/data/datasheet_curves/3C95/`.

License: **GPL-3.0** (`LICENSE` in this folder). Anything distributed that is built on
this data must also be GPL-3.0; using the values in simulations, reports and papers is
fine with a citation.

Columns: `b` peak flux density (T), `p_v` loss density (W/m³), `f` frequency (Hz), `T` temperature (°C).

| File | Curves |
|---|---|
| `p_v_over_b_at_f_T.csv` | Pv vs B at 100 °C: 100, 200, 400 kHz |
| `p_v_over_T_at_f_b.csv` | Pv vs T: 100 kHz/0.1 T, 100 kHz/0.2 T, 200 kHz/0.1 T, 400 kHz/0.05 T |

## Notes

- Checked against an independent extraction (OpenMagnetics script): agrees within 2%, see `../comparison/`.
- Paderborn's 3C95 **B-H** data (not copied here) has its 25 °C and 100 °C labels swapped; these loss files are correct.
