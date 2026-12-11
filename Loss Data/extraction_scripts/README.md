# Loss-extraction scripts (generic, all materials)

The scripts OpenMagnetics uses to read core-loss curves out of manufacturer datasheets,
copied **unmodified** from https://github.com/OpenMagnetics/MAS `scripts/` (commit
`bb8391e`, 2026-12-07; list in `SOURCE.json`).

License: **Apache-2.0** (`LICENSE.md` in this folder). Keep it with the scripts and note
any changes you make to them.

Outputs go in the material's own folder: `Loss Data/<MATERIAL>/openmagnetics_extraction/`,
with a README there recording the datasheet edition and the exact command used.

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

## Using them on a new datasheet

- Run from the repository root or give the full script path; write the output into
  `Loss Data/<MATERIAL>/openmagnetics_extraction/`.
- Read each figure's axis ranges and curve labels off the datasheet and pass them as
  arguments (see the docstring at the top of each script).
- **Always check a few extracted points against the printed figure.** Older PDFs can be
  stored differently from the ones a script was written for. Example: in the 2015 3C95
  Ferroxcube sheet the Pv-vs-T figure is stored with a flipped vertical axis, so
  `extract-ferroxcube-loss.py` needs `y=800,0` and the curve pairs in reverse order
  (details in `Loss Data/3C95/openmagnetics_extraction/README.md`).
