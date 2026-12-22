# Magnetic-Material-Database

A working copy of open magnetic-component data, kept here so our lab can process it
(B-H curves for FEM, loss coefficients, comparisons) without depending on upstream
repositories changing under us.

The source data is stored **unmodified** under `sources/`. Anything we derive from it
will go in separate folders, so the raw data and our processing never mix.

## Sources

| Source | Folder | Upstream | Version in this repo | License |
|---|---|---|---|---|
| OpenMagnetics MAS | `sources/openmagnetics/` | https://github.com/OpenMagnetics/MAS | commit `bb8391e` (2026-12-07) | Apache 2.0 |

The exact commit and retrieval date are in `sources/openmagnetics/SOURCE.json`.
Every file was checked against upstream's own `MANIFEST.sha256` when copied.

## What is in the OpenMagnetics data

One JSON record per line (`.ndjson`). All values are SI: A/m, T, W/m³, °C, kg/m³, Ω·m.

| File | Records | Contents |
|---|---|---|
| `core_materials.ndjson` | 1155 | Core materials: permeability (initial, complex, some amplitude), saturation, remanence, coercive force, Curie temperature, density, resistivity, core-loss models (Steinmetz, Roshen, manufacturer models), B-H loops for 35 materials, and provenance for each value |
| `cores.ndjson` | 18943 | Commercial cores (shape + material + gapping) |
| `cores_stock.ndjson` | 1573 | Cores with distributor stock information |
| `core_shapes.ndjson` | 2287 | Core geometries (E, ETD, PQ, RM, toroids, planar, ...) |
| `bobbins.ndjson` | 525 | Bobbins |
| `wires.ndjson` | 4352 | Round, litz, rectangular and foil wires |
| `wire_materials.ndjson` | 2 | Conductor materials (copper, aluminium) |
| `insulation_materials.ndjson` | 42 | Insulation materials |

Materials by class: 749 ferrite, 369 powder, 23 nanocrystalline, 7 amorphous, 7 electrical steel.

**Not included:** `advanced_core_materials.ndjson` (about 150 MB) is stored with Git LFS
upstream and is not copied yet. Run the update script with `--with-lfs` on a machine
with `git lfs` installed to fetch it.

### Where the numbers come from

OpenMagnetics compiles **manufacturer datasheet and database values** (digitized curves,
published tables, manufacturer loss models). It does not contain lab measurements of
its own. Each material's `provenance` field says where each value came from.
Treat datasheet values as typical: real cores vary, often by ±20% in permeability.

### B-H loops

35 materials have a datasheet B-H loop (`bhCycle`, usually at 25 °C and 100 °C, about
30-40 points per temperature, rising branch then falling branch):

Fair-Rite 75, 77, 78, 79, 80, 98 · Ferroxcube 3C90, 3C91, 3C94, 3C95, 3C96, 3C97, 3C98,
3E25, 3E26, 3E27, 3E6, 3F3, 3F36, 3F37, 3F4 · Magnetics F, J, P, R ·
TDK N27, N30, N48, N49, N87, N92, N97, T35, T37, T38

These are hysteresis loops, not single-valued normal curves, so they need processing
before use as a nonlinear B-H curve in FEM tools such as Ansys Maxwell.

## Quick look-up table

`inventory/openmagnetics_core_materials.csv` has one row per material: manufacturer,
class, initial permeability, saturation, remanence, coercive force, which data exists
(B-H loop, complex permeability, loss models and their frequency range), and the
datasheet link. It only lists what each record contains; it does not change any values.

## Updating from upstream

```bash
python scripts/update_openmagnetics.py              # latest upstream
python scripts/update_openmagnetics.py --ref <sha>  # a specific upstream commit
python scripts/update_openmagnetics.py --with-lfs   # also fetch advanced_core_materials
```

The script clones upstream into a temporary folder, verifies checksums, replaces
`sources/openmagnetics/`, records the new commit in `SOURCE.json` and rebuilds the
inventory. Commit the result with the upstream commit in the message, so any FEM or
report result can be traced back to the exact data version used.
Requirements: Python 3.9+ and `git`; no Python packages.

## Loss Data

Core-loss data (Pv vs B, f, T) lives in its own section, [`Loss Data/`](Loss%20Data/),
organized by material, with its own per-folder licenses:

- `Loss Data/extraction_scripts/`: OpenMagnetics' generic loss-extraction scripts, Apache-2.0.
- `Loss Data/<MATERIAL>/paderborn/`: datasheet loss curves from Paderborn University's
  materialdatabase (3C95, N49, N87, N95), GPL-3.0.
- `Loss Data/<MATERIAL>/openmagnetics_extraction/`: our output from the extraction scripts (3C95 so far).
- `Loss Data/<MATERIAL>/openmagnetics_steinmetz/`: OpenMagnetics Steinmetz fits evaluated on a B grid (3C90).
- `Loss Data/<MATERIAL>/comparison/`: cross-checks between sources. For 3C95 they agree within 2%.

## Simulation Space Viswashh

Processed curves for FEM, one folder per material, each with `BH/` (B-H work) and
`BP/` (B-P loss work): see [`Simulation Space Viswashh/`](Simulation%20Space%20Viswashh/).

## Repository layout

```
sources/openmagnetics/     unmodified upstream data, its LICENSE and SOURCE.json
inventory/                 generated look-up tables (rebuildable from sources/)
scripts/                   update and inventory scripts
Loss Data/                 core-loss data, extraction scripts and cross-checks (own licenses)
Simulation Space Viswashh/ processed curves for FEM (B-H curves, plots, interactive pages)
```

## License and attribution

The OpenMagnetics data is © the OpenMagnetics contributors, used under the Apache
License 2.0 (`sources/openmagnetics/LICENSE.md`). Keep that license file with the data,
note changes in anything derived from it, and cite OpenMagnetics in publications that
use these values.
