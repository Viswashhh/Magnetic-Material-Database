# 3C95: loss data extracted with the OpenMagnetics script (trial 1)

Produced with `Loss Data/extraction_scripts/extract-ferroxcube-loss.py` (OpenMagnetics,
Apache-2.0, unmodified). Units: B in T, Pv in W/m³, f in Hz, T in °C.

| File | Contents |
|---|---|
| `3C95_points.json` | Raw script output: 82 points (`f`, `B`, `T`, `Pv`) |
| `3C95_Pv_vs_B_100C.csv` | Datasheet Fig. 4: Pv vs B at 100 °C for 100, 200, 400 kHz (10 points per line) |
| `3C95_Pv_vs_T.csv` | Datasheet Fig. 5: Pv vs T, 0-120 °C, for 100 kHz/0.1 T, 100 kHz/0.2 T, 200 kHz/0.1 T, 400 kHz/0.05 T |

Source document: Ferroxcube "3C95 Material specification", edition dated 2015 October 2
(4 pages, made with FrameMaker 6.0), page 3, Fig. 4 and Fig. 5. The PDF is Ferroxcube's
copyrighted document and is not stored here.
SHA-256 of the PDF used: `21dd5bfbd5408100978696f862086e243bf79b981b44a2f4ba3f0f67dae8b227`.

Command used, run from the repository root:

```bash
python3 "Loss Data/extraction_scripts/extract-ferroxcube-loss.py" 3c95.pdf --material 3C95 --page 3 \
  --loss-vs-b T=100 x=1,1000 y=10,10000 f=400,200,100 \
  --loss-vs-t x=0,120 y=800,0 pairs=100/100,400/50,200/100,100/200 \
  --line-samples 10 > "Loss Data/3C95/openmagnetics_extraction/3C95_points.json"
```

**Note on Fig. 5 for this datasheet edition.** In this older PDF the Pv-vs-T figure is
stored with its vertical axis flipped relative to the newer Ferroxcube sheets the script
was written for. Run with the normal settings (`y=0,800`,
`pairs=100/200,200/100,400/50,100/100`) and every value comes out as 800 minus the true
value, with the curve labels in reverse order. The command above compensates by giving
the axis as `y=800,0` and listing the pairs in reverse. The result was checked against
the printed curves (e.g. 100 kHz/0.2 T: 300 kW/m³ at 0 °C, minimum near 60 °C, 370 kW/m³
at 120 °C) and against the independent Paderborn digitization (within 1.4%, see
`../comparison/`).

License note: the data are read from Ferroxcube's datasheet; the extraction tool is
Apache-2.0 (see `Loss Data/extraction_scripts/LICENSE.md`).
