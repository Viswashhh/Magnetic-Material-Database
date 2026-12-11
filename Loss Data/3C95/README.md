# 3C95 loss data (Ferroxcube, MnZn ferrite)

Units: B in T, Pv in W/m³ (plots in kW/m³), f in Hz, T in °C.

| Folder | Contents | License |
|---|---|---|
| [`paderborn/`](paderborn/) | Datasheet loss curves digitized by Paderborn University (trial 2) | GPL-3.0 |
| [`openmagnetics_extraction/`](openmagnetics_extraction/) | Loss curves extracted with the OpenMagnetics script (trial 1), with the exact command | data from the Ferroxcube datasheet; tool Apache-2.0 |
| [`comparison/`](comparison/) | Trial 1 vs trial 2: script, table, plot | our own work, cites both |

**Result:** the two extractions agree within 2% on every curve.

![3C95 loss, trial 1 vs trial 2](comparison/3C95_loss_trial1_vs_trial2.png)

Things to know when using these numbers:
- The datasheet is internally inconsistent: at 100 °C, Fig. 4 (Pv vs B) gives up to 37%
  more loss than Fig. 5 (Pv vs T) at low flux (100 kHz, 0.1 T: 43 vs 31 kW/m³). Fig. 4's
  lines are straight-line idealizations; Fig. 5 is likely closer at low flux.
- The datasheet has no loss data below 100 kHz. Values at 20-50 kHz need extrapolation
  or measurement.

Processed curves for simulation (B-H and B-P) are in
[`Simulation Space Viswashh/3C95/`](../../Simulation%20Space%20Viswashh/3C95/).
