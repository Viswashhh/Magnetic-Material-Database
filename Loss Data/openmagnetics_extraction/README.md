# OpenMagnetics loss-extraction scripts

The scripts OpenMagnetics uses to read core-loss curves out of manufacturer datasheets,
copied **unmodified** from https://github.com/OpenMagnetics/MAS `scripts/` (commit
`bb8391e`, 2026-12-07; list in `SOURCE.json`), plus the output we produced with them.

License: **Apache-2.0** (`LICENSE.md` in this folder).

## Scripts

| Script | Reads |
|---|---|
| `extract-ferroxcube-loss.py` | Ferroxcube material sheets (vector PDF): Pv vs B and Pv vs T figures |
| `extract-ferroxcube-loss-1518.py` | Newer Ferroxcube sheets (uses `extract-dmegc-loss.py`) |
| `extract-tdk-loss.py`, `extract-tdk-loss-2026.py` | TDK material sheets |
| `extract-dmegc-loss.py`, `extract-dmegc-tdk-huohyow-loss.py` | DMEGC, and a combined DMEGC/TDK/Huoh Yow run |
| `extract-proterial-loss.py`, `extract-samwha-loss.py`, `extract-samwha-proterial-mb-loss.py` | Proterial, Samwha |
| `extract-cosmo-loss.py`, `extract-jfe-loss.py`, `extract-tdg-ferrite-loss.py` | Cosmo, JFE, TDG ferrites |
| `digitize-fair-rite-loss.py`, `digitize-huohyow-loss.py`, `digitize-tdg-powder-loss.py` | Raster (image) datasheets: Fair-Rite, Huoh Yow, TDG powder |
| `audit-loss-identifiability.py` | Checks loss fits in the OpenMagnetics database (not an extractor) |

Some scripts load each other from this folder, so keep them together.
Requirements vary per script: `pdftocairo` (poppler-utils) for the Ferroxcube vector
extractor; PyMuPDF (`fitz`), numpy, scipy and Pillow for others.

## Output: 3C95

Folder `output/3C95/`:

| File | Contents |
|---|---|
| `3C95_points.json` | Raw script output: 82 points (`f` Hz, `B` T, `T` °C, `Pv` W/m³) |
| `3C95_Pv_vs_B_100C.csv` | Fig. 4: Pv vs B at 100 °C for 100, 200, 400 kHz (10 points per line) |
| `3C95_Pv_vs_T.csv` | Fig. 5: Pv vs T, 0-120 °C, for 100 kHz/0.1 T, 100 kHz/0.2 T, 200 kHz/0.1 T, 400 kHz/0.05 T |

Source document: Ferroxcube "3C95 Material specification", edition dated 2015 October 2
(4 pages, made with FrameMaker 6.0), page 3, Fig. 4 and Fig. 5.
SHA-256 of the PDF used: `21dd5bfbd5408100978696f862086e243bf79b981b44a2f4ba3f0f67dae8b227`.

Command used, run from this folder:

```bash
python3 scripts/extract-ferroxcube-loss.py 3c95.pdf --material 3C95 --page 3 \
  --loss-vs-b T=100 x=1,1000 y=10,10000 f=400,200,100 \
  --loss-vs-t x=0,120 y=800,0 pairs=100/100,400/50,200/100,100/200 \
  --line-samples 10 > output/3C95/3C95_points.json
```

**Note on Fig. 5 for this datasheet edition.** In this older PDF the Pv-vs-T figure is
stored with its vertical axis flipped relative to the newer Ferroxcube sheets the script
was written for. Run with the normal settings (`y=0,800`,
`pairs=100/200,200/100,400/50,100/100`) and every value comes out as 800 minus the true
value, with the curve labels in reverse order. The command above compensates by giving
the axis as `y=800,0` and listing the pairs in reverse. The result was checked against
the printed curves (e.g. 100 kHz/0.2 T: 300 kW/m³ at 0 °C, minimum near 60 °C, 370 kW/m³
at 120 °C) and against the independent Paderborn digitization (within 1.4%).
Always sanity-check a few points against the printed figure when using these scripts
on a new datasheet.
