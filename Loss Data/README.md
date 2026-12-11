# Loss Data

Core-loss data (specific power loss Pv vs peak flux density B, frequency f and
temperature T), organized **by material**, plus the generic tools used to extract it.

**Units in every data file: B in T, Pv in W/m³, f in Hz, T in °C.** Plots show Pv in kW/m³.

## Layout

```
Loss Data/
  extraction_scripts/          generic loss-extraction scripts (OpenMagnetics, Apache-2.0)
  <MATERIAL>/
    paderborn/                 Paderborn datasheet loss curves for this material (GPL-3.0)
    openmagnetics_extraction/  our output from extraction_scripts for this material
    comparison/                cross-check of the sources for this material
```

## Materials

| Material | Paderborn curves | OpenMagnetics extraction | Cross-check |
|---|---|---|---|
| [3C95](3C95/) (Ferroxcube) | Pv-B, Pv-T | Pv-B, Pv-T (2015 datasheet) | agree within 2% |
| [N49](N49/) (TDK) | Pv-B, Pv-T, Pv-f | not yet | not yet |
| [N87](N87/) (TDK) | Pv-B, Pv-T, Pv-f | not yet | not yet |
| [N95](N95/) (TDK) | Pv-B, Pv-T, Pv-f | not yet | not yet |

Adding a material: create `Loss Data/<MATERIAL>/`, run the matching script from
`extraction_scripts/` on its datasheet into `<MATERIAL>/openmagnetics_extraction/`
(record the datasheet edition and command in a README there), and compare with any
other source in `<MATERIAL>/comparison/`.

## Licenses

Licenses apply per folder inside this section, not to the whole repository. Each
imported folder carries its upstream license file and a `SOURCE.json` with the exact
upstream commit.

- `<MATERIAL>/paderborn/` folders are GPL-3.0. Anything distributed that is built on this
  data must also be GPL-3.0. Using the values in simulations, reports and papers is fine
  with a citation.
- `extraction_scripts/` is Apache-2.0. Keep the license file with the scripts and note any
  changes made to them.
- `openmagnetics_extraction/` and `comparison/` folders are our own work, made from
  manufacturer datasheets and the sources above; cite them when reusing the values.

Datasheet PDFs are the manufacturers' copyrighted documents and are not stored here.
Each extraction README records which datasheet edition was used.
