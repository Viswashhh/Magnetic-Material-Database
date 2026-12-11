# N49: Paderborn loss curves

Datasheet core-loss curves for TDK N49, digitized by Paderborn University, Department of
Power Electronics and Electrical Drives (LEA): https://github.com/upb-lea/materialdatabase
(commit `04fff8e`, 2026-08-27; details in `SOURCE.json`). Copied **unmodified** from
`materialdatabase/data/datasheet_curves/N49/`.

License: **GPL-3.0** (`LICENSE` in this folder). Anything distributed that is built on
this data must also be GPL-3.0; using the values in simulations, reports and papers is
fine with a citation.

Columns: `b` peak flux density (T), `p_v` loss density (W/m³), `f` frequency (Hz), `T` temperature (°C).

| File | Curves |
|---|---|
| `p_v_over_b_at_f_T.csv` | Pv vs B at 500 kHz: 25, 80, 100 °C |
| `p_v_over_T_at_f_b.csv` | Pv vs T at 500 kHz: 12.5, 25, 50, 100 mT |
| `p_v_over_f_at_b_T.csv` | Pv vs f, 25 kHz-1 MHz: 12.5-300 mT at 25, 80, 100 °C |

## Notes

- Not yet cross-checked against a second source.
