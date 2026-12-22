#!/usr/bin/env python3
"""Rebuild the 3C90 virgin B-H curve at 100 °C from the OpenMagnetics data in this repo.

Input : sources/openmagnetics/data/core_materials.ndjson  (Ferroxcube 3C90, bhCycle at 100 °C)
Output: 3C90_virgin_curve_100C.tab  (H in A/m, B in T, tab separated, no header)
        3C90_virgin_curve_100C.png  (curve plotted over the datasheet loop)
        3C90_virgin_curve_100C.html (interactive version for GitHub Pages, built
                                     from page_template.html.tmpl with the data embedded)

Method
  1. Split the 100 °C loop into its rising and falling branch at the loop tip (max H).
  2. Loop midline: at each B level, H = mean of rising-branch H and falling-branch H.
  3. Virgin curve: start at the origin with the datasheet initial permeability
     (mu_i = 3963 at 100 °C, OpenMagnetics permeability.initial) and blend into the midline with a cosine weight that
     reaches zero at B = 0.318 T. Above 0.318 T the curve follows the midline.
  4. Keep the curve inside the loop: H is limited to the rising-branch H at the same B.
  5. End at the loop tip (236.801 A/m, 0.35339 T).

Needs numpy and matplotlib.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]   # <repo>/Simulation Space Viswashh/3C90/BH
SRC = REPO / "sources" / "openmagnetics" / "data" / "core_materials.ndjson"

MU0 = 4e-7 * np.pi
TEMPERATURE = 100.0
MU_I = 3963.47     # initial permeability of 3C90 at 100 °C (OpenMagnetics permeability.initial)
B_BLEND_END = 0.318 # T (0.9 x loop-tip B 0.353 T), where the virgin curve joins the loop midline


def load_loop():
    for line in SRC.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = json.loads(line)
        if m.get("name") == "3C90" and m.get("manufacturerInfo", {}).get("name") == "Ferroxcube":
            pts = [(p["magneticField"], p["magneticFluxDensity"]) for p in m["bhCycle"]
                   if p["temperature"] == TEMPERATURE]
            tip = max(range(len(pts)), key=lambda i: pts[i][0])
            rising = np.array(sorted(pts[: tip + 1], key=lambda p: p[1]))
            falling = np.array(sorted(pts[tip + 1:], key=lambda p: p[1]))
            return rising, falling, np.array(pts[tip])
    raise SystemExit("3C90 not found in " + str(SRC))


def main():
    rising, falling, tip = load_loop()
    Hr, Br = rising[:, 0], rising[:, 1]
    Hf, Bf = falling[:, 0], falling[:, 1]

    # loop midline on the B levels where both branches exist
    b_lo, b_hi = max(Br.min(), Bf.min()), min(Br.max(), Bf.max())
    Bm = np.unique(np.r_[Br, Bf])
    Bm = Bm[(Bm >= b_lo) & (Bm <= b_hi)]
    Hm = (np.interp(Bm, Br, Hr) + np.interp(Bm, Bf, Hf)) / 2
    Hm, Bm = np.r_[0.0, Hm, tip[0]], np.r_[0.0, Bm, tip[1]]

    # virgin curve
    B = np.unique(np.r_[np.arange(0, B_BLEND_END + 1e-9, 0.01), Bm])
    B = B[B <= Bm.max()]
    h_mid = np.interp(B, Bm, Hm)
    h_line = B / (MU0 * MU_I)
    w = np.where(B < B_BLEND_END, 0.5 * (1 + np.cos(np.pi * B / B_BLEND_END)), 0.0)
    H = h_mid + (h_line - h_mid) * w
    H = np.minimum(H, np.interp(B, Br, Hr, left=np.inf))

    keep = [0]
    for i in range(1, len(B)):
        if H[i] > H[keep[-1]] + 1e-6:
            keep.append(i)
    H, B = H[keep], B[keep]
    assert np.all(np.diff(H) > 0) and np.all(np.diff(B) > 0)

    np.savetxt(HERE / "3C90_virgin_curve_100C.tab", np.c_[H, B], fmt=["%.3f", "%.5f"], delimiter="\t")

    fig, ax = plt.subplots(figsize=(8, 5.5), dpi=200)
    ax.plot(Hr, Br, "-", color="#9cc3e6", lw=1.3, label="rising branch (datasheet)")
    ax.plot(Hf, Bf, "-", color="#f2bf8f", lw=1.3, label="falling branch (datasheet)")
    ax.plot(Hm, Bm, ":", color="#777", lw=1.3, label="loop midline")
    ax.plot(H, B, "-o", color="#111", ms=3, lw=2, label="virgin curve estimate (file)")
    hh = np.linspace(0, 25, 5)
    ax.plot(hh, MU0 * MU_I * hh, "--", color="#c0392b", lw=1, label="µi ≈ 3963 slope")
    ax.set_xlabel("H (A/m)")
    ax.set_ylabel("B (T)")
    ax.set_xlim(-25, 260)
    ax.set_ylim(0, 0.40)
    ax.grid(alpha=0.3)
    ax.axvline(0, color="k", lw=0.8)
    ax.set_title("3C90 at 100 °C: virgin magnetization curve estimate")
    ax.legend(loc="lower right", fontsize=8.5)
    plt.tight_layout()
    plt.savefig(HERE / "3C90_virgin_curve_100C.png")

    # interactive page (GitHub Pages): same data, embedded as JSON
    data = {
        "virgin": [[round(float(h), 3), round(float(b), 5)] for h, b in zip(H, B)],
        "rising": rising.round(5).tolist(),
        "falling": falling.round(5).tolist(),
        "midline": [[round(float(h), 3), round(float(b), 5)] for h, b in zip(Hm, Bm)],
        "mu_i": MU_I,
        "b_blend_end": B_BLEND_END,
        "temperature": TEMPERATURE,
    }
    template = (HERE / "page_template.html.tmpl").read_text(encoding="utf-8")
    (HERE / "3C90_virgin_curve_100C.html").write_text(
        template.replace("/*__DATA__*/null", json.dumps(data).replace("<", "\\u003c")), encoding="utf-8")
    print(f"Wrote {len(H)} points, ending at H = {H[-1]:.3f} A/m, B = {B[-1]:.5f} T")


if __name__ == "__main__":
    main()
