# 3C90 loss data (Ferroxcube, MnZn ferrite)

Units: B in T, Pv in W/m³ (plots in kW/m³), f in Hz, T in °C.

| Folder | Contents | License |
|---|---|---|
| [`openmagnetics_extraction/`](openmagnetics_extraction/) | Datasheet loss curves extracted with the OpenMagnetics script, with the exact command | data from the Ferroxcube datasheet; tool Apache-2.0 |
| [`openmagnetics_steinmetz/`](openmagnetics_steinmetz/) | OpenMagnetics Steinmetz fit at 100 kHz, 100 °C (reference only) | coefficients from OpenMagnetics MAS (Apache-2.0); script our own |

**Use the datasheet extraction.** The Steinmetz fit reads 21-39% lower than datasheet
Fig. 6 at 100 kHz, 100 °C (0.25 T: −21%, 0.1 T: −39%).

Internal consistency of the datasheet at 100 °C (Fig. 6 vs Fig. 7): 100 kHz/0.1 T 72 vs 67,
100 kHz/0.2 T 481 vs 466, 200 kHz/0.1 T 254 vs 262, 25 kHz/0.2 T 66 vs 66 kW/m³.
No Paderborn data for 3C90 (they have loss curves only for 3C95, N49, N87, N95).

Processed curves for simulation are in
[`Simulation Space Viswashh/3C90/`](../../Simulation%20Space%20Viswashh/3C90/).
