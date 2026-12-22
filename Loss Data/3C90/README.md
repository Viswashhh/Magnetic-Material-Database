# 3C90 loss data (Ferroxcube, MnZn ferrite)

Units: B in T, Pv in W/m³ (plots in kW/m³), f in Hz, T in °C.

| Folder | Contents | License |
|---|---|---|
| [`openmagnetics_steinmetz/`](openmagnetics_steinmetz/) | OpenMagnetics Steinmetz fit evaluated at 100 kHz, 100 °C, with the script | coefficients from OpenMagnetics MAS (Apache-2.0); script our own |

No datasheet extraction and no Paderborn data yet (Paderborn has loss curves only for
3C95, N49, N87, N95). These are fitted values; cross-check against the datasheet Pv-B
figure before quoting absolute losses.

Processed curves for simulation are in
[`Simulation Space Viswashh/3C90/`](../../Simulation%20Space%20Viswashh/3C90/).
