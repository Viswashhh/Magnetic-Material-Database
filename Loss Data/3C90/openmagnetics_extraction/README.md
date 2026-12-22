# 3C90: loss data extracted with the OpenMagnetics script

Produced with `Loss Data/extraction_scripts/extract-ferroxcube-loss.py` (OpenMagnetics,
Apache-2.0, unmodified). Units: B in T, Pv in W/m³, f in Hz, T in °C.

| File | Contents |
|---|---|
| `3C90_points.json` | Raw script output: 92 points (`f`, `B`, `T`, `Pv`) |
| `3C90_Pv_vs_B_100C.csv` | Datasheet Fig. 6: Pv vs B at 100 °C for 25, 50, 100, 200 kHz (10 points per line) |
| `3C90_Pv_vs_T.csv` | Datasheet Fig. 7: Pv vs T, 0-120 °C, for 100 kHz/0.2 T, 200 kHz/0.1 T, 100 kHz/0.1 T, 25 kHz/0.2 T |

Source document: Ferroxcube "3C90 Material specification", edition dated 2008 Sep 01
(supersedes September 2004; 4 pages), page 3, Fig. 6 and Fig. 7. Same file as the
OpenMagnetics B-H loop digitization. The PDF is Ferroxcube's copyrighted document and is
not stored here.
SHA-256 of the PDF used: `803f0da1bbc44a82a52f323ce7c0fcf631431d823334f0396ab68715e87fd9d6`.

Command used, run from the repository root:

```bash
python3 "Loss Data/extraction_scripts/extract-ferroxcube-loss.py" 3c90.pdf --material 3C90 --page 3 \
  --loss-vs-b T=100 x=1,1000 y=10,10000 f=200,100,50,25 \
  --loss-vs-t x=0,120 y=0,800 pairs=100/200,200/100,100/100,25/200 \
  --line-samples 10 > "Loss Data/3C90/openmagnetics_extraction/3C90_points.json"
```

Unlike the 3C95 sheet, this edition's Fig. 7 is not flipped: normal axis settings give
the printed values (100 kHz/0.2 T: 769 kW/m³ at 0 °C, minimum ≈ 463 near 89 °C,
551 at 120 °C). The CSVs are split from the JSON: Fig. 7 points are those with an
(f, B) pair listed above.

License note: the data are read from Ferroxcube's datasheet; the extraction tool is
Apache-2.0 (see `Loss Data/extraction_scripts/LICENSE.md`).
