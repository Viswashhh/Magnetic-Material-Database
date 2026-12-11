# Loss Data

Core-loss data (specific power loss Pv vs peak flux density B, frequency f and
temperature T) for core materials, with the tools used to extract it and cross-checks
between independent sources.

**Units in every file: B in T, Pv in W/m³, f in Hz, T in °C.** Plots show Pv in kW/m³.

## Contents

| Folder | What | License |
|---|---|---|
| [`paderborn/`](paderborn/) | Datasheet loss curves digitized by Paderborn University (upb-lea/materialdatabase) for 3C95, N49, N87, N95 | GPL-3.0, `paderborn/LICENSE` |
| [`openmagnetics_extraction/`](openmagnetics_extraction/) | OpenMagnetics' loss-extraction scripts (16, unmodified) and their output for 3C95 | Apache-2.0, `openmagnetics_extraction/LICENSE.md` |
| [`comparison/`](comparison/) | Cross-checks between the two, per material | see below |

## Licenses

Licenses apply per folder, not to the whole repository. Each imported folder carries
its upstream license file and a `SOURCE.json` with the exact upstream commit.

- `paderborn/` is GPL-3.0. Anything distributed that is built on this data must also be
  GPL-3.0. Using the values in simulations, reports and papers is fine; cite the source.
- `openmagnetics_extraction/` is Apache-2.0. Keep the license file with the scripts and
  note any changes made to them.
- `comparison/` is our own work. It reads both sources; the plots and tables show values
  from both, so cite both when reusing them.

Datasheet PDFs are the manufacturers' copyrighted documents and are not stored here.
Each output records which datasheet edition it came from.

## Results so far

**3C95**: the two extractions agree within 2% on every curve (mean difference below 1%).
See [`comparison/3C95/`](comparison/3C95/).

![3C95 loss, trial 1 vs trial 2](comparison/3C95/3C95_loss_trial1_vs_trial2.png)

Things to know when using the 3C95 numbers:
- The datasheet itself is internally inconsistent: at 100 °C, Fig. 4 (Pv vs B) gives up to
  37% more loss than Fig. 5 (Pv vs T) at low flux (100 kHz, 0.1 T: 43 vs 31 kW/m³). Fig. 4's
  lines are straight-line idealizations; Fig. 5 is likely closer at low flux.
- The datasheet has no loss data below 100 kHz. Values at 20-50 kHz need extrapolation
  (for example the OpenMagnetics Steinmetz fit for 25-150 kHz) or measurement.
