#!/usr/bin/env python3
"""Cross-check the 3C95 core-loss data from two independent extractions of the same
Ferroxcube datasheet figures.

  Trial 1: OpenMagnetics extraction script run on the 3C95 datasheet
           (Loss Data/openmagnetics_extraction/output/3C95/3C95_points.json)
  Trial 2: Paderborn University materialdatabase digitization
           (Loss Data/paderborn/datasheet_curves/3C95/*.csv)

Both contain Fig. 4 (Pv vs peak B at 100 °C; 100, 200, 400 kHz) and Fig. 5
(Pv vs temperature for 100 kHz/0.1 T, 100 kHz/0.2 T, 200 kHz/0.1 T, 400 kHz/0.05 T).

Writes comparison_3C95.csv (differences per curve) and 3C95_loss_trial1_vs_trial2.png.
Difference = trial 2 / trial 1 - 1, evaluated on a common grid inside the overlapping range
(log-log interpolation for Pv-B, linear for Pv-T). Needs numpy and matplotlib.
"""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
LOSS = HERE.parent.parent
T1 = LOSS / "openmagnetics_extraction" / "output" / "3C95" / "3C95_points.json"
T2B = LOSS / "paderborn" / "datasheet_curves" / "3C95" / "p_v_over_b_at_f_T.csv"
T2T = LOSS / "paderborn" / "datasheet_curves" / "3C95" / "p_v_over_T_at_f_b.csv"

FIG4_FREQS = (100e3, 200e3, 400e3)
FIG5_PAIRS = ((100e3, 0.2), (200e3, 0.1), (400e3, 0.05), (100e3, 0.1))


def load():
    pts = json.loads(T1.read_text())["points"]
    n4 = 10 * len(FIG4_FREQS)              # extractor emits Fig. 4 first, 10 samples per line
    fig4, fig5 = pts[:n4], pts[n4:]
    b2 = list(csv.DictReader(T2B.open()))
    t2 = list(csv.DictReader(T2T.open()))
    return fig4, fig5, b2, t2


def main():
    fig4, fig5, b2, t2 = load()
    rows = []
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.4), dpi=170)
    colours = ["#1f6fb2", "#d9822b", "#2e8b57", "#8e44ad"]

    for f, c in zip(FIG4_FREQS, colours):
        a = np.array(sorted((p["B"], p["Pv"]) for p in fig4 if p["f"] == f))
        b = np.array(sorted((float(r["b"]), float(r["p_v"])) for r in b2 if float(r["f"]) == f))
        lo, hi = max(a[0, 0], b[0, 0]), min(a[-1, 0], b[-1, 0])
        grid = np.geomspace(lo, hi, 40)
        pa = np.exp(np.interp(np.log(grid), np.log(a[:, 0]), np.log(a[:, 1])))
        pb = np.exp(np.interp(np.log(grid), np.log(b[:, 0]), np.log(b[:, 1])))
        d = (pb / pa - 1) * 100
        beta1 = np.polyfit(np.log(a[:, 0]), np.log(a[:, 1]), 1)[0]
        beta2 = np.polyfit(np.log(b[:, 0]), np.log(b[:, 1]), 1)[0]
        rows.append({"figure": "Fig.4 Pv vs B, 100 C", "curve": f"{f/1e3:.0f} kHz",
                     "range": f"{lo:.4f}-{hi:.4f} T", "mean_diff_pct": f"{d.mean():+.2f}",
                     "max_abs_diff_pct": f"{np.abs(d).max():.2f}",
                     "slope_trial1": f"{beta1:.3f}", "slope_trial2": f"{beta2:.3f}"})
        ax[0].loglog(b[:, 0], b[:, 1] / 1e3, "-", color=c, lw=5, alpha=0.3, label=f"{f/1e3:.0f} kHz, trial 2 (Paderborn)")
        ax[0].loglog(a[:, 0], a[:, 1] / 1e3, "o", color=c, ms=4.5, label=f"{f/1e3:.0f} kHz, trial 1 (OpenMagnetics script)")

    for (f, bv), c in zip(FIG5_PAIRS, colours):
        a = np.array(sorted((p["T"], p["Pv"]) for p in fig5 if p["f"] == f and abs(p["B"] - bv) < 1e-9))
        b = np.array(sorted((float(r["T"]), float(r["p_v"])) for r in t2
                            if float(r["f"]) == f and abs(float(r["b"]) - bv) < 1e-9))
        grid = np.linspace(max(a[0, 0], b[0, 0]), min(a[-1, 0], b[-1, 0]), 40)
        d = (np.interp(grid, b[:, 0], b[:, 1]) / np.interp(grid, a[:, 0], a[:, 1]) - 1) * 100
        rows.append({"figure": "Fig.5 Pv vs T", "curve": f"{f/1e3:.0f} kHz, {bv:.2f} T",
                     "range": f"{grid[0]:.1f}-{grid[-1]:.1f} C", "mean_diff_pct": f"{d.mean():+.2f}",
                     "max_abs_diff_pct": f"{np.abs(d).max():.2f}", "slope_trial1": "", "slope_trial2": ""})
        ax[1].plot(b[:, 0], b[:, 1] / 1e3, "-", color=c, lw=5, alpha=0.3)
        ax[1].plot(a[:, 0], a[:, 1] / 1e3, "o", color=c, ms=4.5, label=f"{f/1e3:.0f} kHz, {bv:.2f} T")

    ax[0].set_xlabel("Peak flux density B (T)")
    ax[0].set_ylabel("Core loss density Pv (kW/m³)")
    ax[0].set_title("3C95 loss vs B at 100 °C (datasheet Fig. 4)")
    ax[0].grid(alpha=0.3, which="both")
    ax[0].set_xlim(0.02, 0.4)
    ax[0].set_ylim(10, 2000)
    ax[0].legend(fontsize=7.5, loc="upper left")
    ax[1].set_xlabel("Temperature (°C)")
    ax[1].set_ylabel("Core loss density Pv (kW/m³)")
    ax[1].set_title("3C95 loss vs temperature (datasheet Fig. 5)")
    ax[1].grid(alpha=0.3)
    ax[1].set_xlim(0, 120)
    ax[1].set_ylim(0, 420)
    ax[1].legend(title="dots: trial 1 · wide line: trial 2", fontsize=8, title_fontsize=8, loc="upper left")
    plt.tight_layout()
    plt.savefig(HERE / "3C95_loss_trial1_vs_trial2.png")

    with (HERE / "comparison_3C95.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['figure']:22s} {r['curve']:16s} mean {r['mean_diff_pct']:>7s}%  max {r['max_abs_diff_pct']:>5s}%")


if __name__ == "__main__":
    main()
