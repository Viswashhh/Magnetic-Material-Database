#!/usr/bin/env python3
"""Build the 3C90 B-P (core loss vs peak flux density) curve at 100 kHz, 100 °C.

Input : Loss Data/3C90/openmagnetics_steinmetz/3C90_Pv_vs_B_100kHz_100C_steinmetz.csv
        (OpenMagnetics Steinmetz fit evaluated on a B grid; B in T, Pv in W/m³)
Output: 3C90_BP_100kHz_100C.tab  (B in T, Pv in kW/m³, tab separated, no header)
        3C90_BP_100kHz_100C.png  (log-log plot, B on the x axis)

These are fitted values, not digitized datasheet points. Needs numpy and matplotlib.
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedFormatter, FixedLocator, NullFormatter

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]   # <repo>/Simulation Space Viswashh/3C90/BP
SRC = REPO / "Loss Data" / "3C90" / "openmagnetics_steinmetz" / "3C90_Pv_vs_B_100kHz_100C_steinmetz.csv"
FREQ = 100e3


def main():
    rows = [r for r in csv.DictReader(SRC.open()) if float(r["f_Hz"]) == FREQ]
    B = np.array([float(r["B_T"]) for r in rows])
    P = np.array([float(r["Pv_W_per_m3"]) for r in rows]) / 1e3   # kW/m³
    order = np.argsort(B)
    B, P = B[order], P[order]

    np.savetxt(HERE / "3C90_BP_100kHz_100C.tab", np.c_[B, P], fmt=["%.5f", "%.3f"], delimiter="\t")
    beta = np.polyfit(np.log(B), np.log(P), 1)[0]

    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=200)
    ax.loglog(B, P, "-o", color="#1f6fb2", lw=2, ms=5, label="3C90, 100 kHz, 100 °C (OpenMagnetics Steinmetz fit)")
    ax.set_xlabel("Peak flux density B (T)")
    ax.set_ylabel("Core loss density Pv (kW/m³)")
    ax.set_title("3C90 core loss vs peak flux density at 100 kHz, 100 °C")
    ax.set_xlim(0.05, 0.4)
    ax.set_ylim(3, 2000)
    ax.grid(alpha=0.35, which="both")
    xt = [0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.4]
    ax.xaxis.set_major_locator(FixedLocator(xt))
    ax.xaxis.set_major_formatter(FixedFormatter([f"{x:g}" for x in xt]))
    ax.xaxis.set_minor_formatter(NullFormatter())
    yt = [5, 10, 20, 50, 100, 200, 500, 1000]
    ax.yaxis.set_major_locator(FixedLocator(yt))
    ax.yaxis.set_major_formatter(FixedFormatter([str(y) for y in yt]))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.text(0.97, 0.05, f"log-log slope β ≈ {beta:.2f}\nPv ∝ B^{beta:.2f}", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=9, color="#333")
    ax.legend(loc="upper left")
    plt.tight_layout()
    plt.savefig(HERE / "3C90_BP_100kHz_100C.png")
    print(f"Wrote {len(B)} points, B {B[0]:.4f}-{B[-1]:.4f} T, Pv {P[0]:.1f}-{P[-1]:.1f} kW/m³, beta {beta:.3f}")


if __name__ == "__main__":
    main()
