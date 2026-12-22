#!/usr/bin/env python3
"""Evaluate the OpenMagnetics Steinmetz model of Ferroxcube 3C90 on a B grid.

Input : sources/openmagnetics/data/core_materials.ndjson (3C90, volumetricLosses.default,
        method "steinmetz", the range that contains FREQ)
Output: 3C90_Pv_vs_B_100kHz_100C_steinmetz.csv  (SI: f_Hz, T_C, B_T, Pv_W_per_m3)

Model (OpenMagnetics MAS convention, SI units):
    Pv = k * f**alpha * B**beta * (ct0 - ct1*T + ct2*T**2)    [W/m3, f in Hz, B in T, T in C]
These are FITTED coefficients, not measured points: no 3C90 datasheet curve was
digitized for this file (the Ferroxcube site was not reachable from the build machine).
"""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]   # <repo>/Loss Data/3C90/openmagnetics_steinmetz
SRC = REPO / "sources" / "openmagnetics" / "data" / "core_materials.ndjson"
FREQ = 100e3
TEMP = 100.0
B_GRID = np.round(np.geomspace(0.05, 0.30, 12), 5)   # T; kept below the 0.35 T loop tip at 100 C


def main():
    for line in SRC.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = json.loads(line)
        if m.get("name") == "3C90" and m.get("manufacturerInfo", {}).get("name") == "Ferroxcube":
            break
    else:
        raise SystemExit("3C90 not found")
    model = next(e for e in m["volumetricLosses"]["default"] if e.get("method") == "steinmetz")
    r = next(x for x in model["ranges"] if x["minimumFrequency"] <= FREQ <= x["maximumFrequency"])
    ct = r["ct0"] - r["ct1"] * TEMP + r["ct2"] * TEMP ** 2
    pv = r["k"] * FREQ ** r["alpha"] * B_GRID ** r["beta"] * ct
    with (HERE / "3C90_Pv_vs_B_100kHz_100C_steinmetz.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["f_Hz", "T_C", "B_T", "Pv_W_per_m3"])
        for b, p in zip(B_GRID, pv):
            w.writerow([f"{FREQ:.0f}", f"{TEMP:g}", f"{b:.5f}", f"{p:.1f}"])
    print(f"range {r['minimumFrequency']:.0f}-{r['maximumFrequency']:.0f} Hz, k={r['k']:.4g}, "
          f"alpha={r['alpha']:.4f}, beta={r['beta']:.4f}, temp factor={ct:.4f}")


if __name__ == "__main__":
    main()
