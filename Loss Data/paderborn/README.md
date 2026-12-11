# Paderborn loss curves

Datasheet core-loss curves digitized by Paderborn University, Department of Power
Electronics and Electrical Drives (LEA), from https://github.com/upb-lea/materialdatabase
(commit `04fff8e`, 2026-08-27; details in `SOURCE.json`).

Files are copied **unmodified** from `materialdatabase/data/datasheet_curves/<MATERIAL>/`.
Only non-empty loss files were copied.

License: **GPL-3.0** (`LICENSE` in this folder).

## Files

Columns: `b` peak flux density (T), `p_v` loss density (W/m³), `f` frequency (Hz), `T` temperature (°C).

| Material | `p_v_over_b_at_f_T` (Pv vs B) | `p_v_over_T_at_f_b` (Pv vs T) | `p_v_over_f_at_b_T` (Pv vs f) |
|---|---|---|---|
| 3C95 (Ferroxcube) | 100, 200, 400 kHz at 100 °C | 100 kHz/0.1 T, 100 kHz/0.2 T, 200 kHz/0.1 T, 400 kHz/0.05 T | none |
| N49 (TDK) | 500 kHz at 25, 80, 100 °C | 500 kHz at 12.5-100 mT | 25 kHz-1 MHz, 12.5-300 mT, at 25, 80, 100 °C |
| N87 (TDK) | 100 kHz at 25, 100 °C | 100 kHz at 25-200 mT | 24-505 kHz, 25-200 mT, at 25, 100 °C |
| N95 (TDK) | 100 kHz at 25, 120 °C | 100 kHz at 25-200 mT | 15 kHz-1 MHz, 25-300 mT, at 25, 100 °C |

## Known issues (left as in the source)

- **N87 `p_v_over_f_at_b_T.csv`:** 45 rows have `b = 25`; this is 25 mT written in the wrong
  unit, i.e. **0.025 T**. Their values match the N87 Pv-vs-B file at 0.025 T within 2%.
  Convert `b = 25` to `0.025` when using this file.
- Paderborn's 3C95 **B-H** data (not copied here) has its 25 °C and 100 °C labels swapped.
  The 3C95 loss files here were checked against an independent extraction and are correct
  (see `../comparison/3C95/`).
