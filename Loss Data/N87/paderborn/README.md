# N87: Paderborn loss curves

Datasheet core-loss curves for TDK N87, digitized by Paderborn University, Department of
Power Electronics and Electrical Drives (LEA): https://github.com/upb-lea/materialdatabase
(commit `04fff8e`, 2026-08-27; details in `SOURCE.json`). Copied **unmodified** from
`materialdatabase/data/datasheet_curves/N87/`.

License: **GPL-3.0** (`LICENSE` in this folder). Anything distributed that is built on
this data must also be GPL-3.0; using the values in simulations, reports and papers is
fine with a citation.

Columns: `b` peak flux density (T), `p_v` loss density (W/m³), `f` frequency (Hz), `T` temperature (°C).

| File | Curves |
|---|---|
| `p_v_over_b_at_f_T.csv` | Pv vs B at 100 kHz: 25, 100 °C |
| `p_v_over_T_at_f_b.csv` | Pv vs T at 100 kHz: 25, 50, 100, 200 mT |
| `p_v_over_f_at_b_T.csv` | Pv vs f, 24-505 kHz: 25-200 mT at 25, 100 °C |

## Notes

- **`p_v_over_f_at_b_T.csv`: 45 rows have `b = 25`.** This is 25 mT written in the wrong unit, i.e. **0.025 T**. Their values match the Pv-vs-B file at 0.025 T within 2%. Convert `b = 25` to `0.025` when using this file (left unmodified here).
- Not yet cross-checked against a second source.
