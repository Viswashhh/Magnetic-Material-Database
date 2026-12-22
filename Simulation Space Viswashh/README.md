# Simulation Space Viswashh

Working space for processed material data used in FEM simulations (Ansys Maxwell).
Everything here is derived from the source data in this repository (`sources/` and
`Loss Data/`), and every folder has the script that produced its files, so results can
be rebuilt and traced to the source data version.

## Layout: one folder per material

```
Simulation Space Viswashh/
  <MATERIAL>/
    BH/   B-H work: virgin curve .tab for Maxwell, plot, interactive page, script
    BP/   B-P work: core loss vs peak flux density .tab, plot, script
```

Units: B-H files have H in A/m and B in T; B-P files have B in T and Pv in kW/m³.
Curve files are tab separated, two columns, no header.

## Materials

| Material | BH | BP |
|---|---|---|
| [3C90](3C90/) (Ferroxcube) | [Virgin curve, 100 °C](3C90/BH/) · [interactive](https://viswashhh.github.io/Magnetic-Material-Database/Simulation%20Space%20Viswashh/3C90/BH/3C90_virgin_curve_100C.html) | [100 kHz, 100 °C (Steinmetz fit)](3C90/BP/) |
| [3C95](3C95/) (Ferroxcube) | [Virgin curve, 100 °C](3C95/BH/) · [interactive](https://viswashhh.github.io/Magnetic-Material-Database/Simulation%20Space%20Viswashh/3C95/BH/3C95_virgin_curve_100C.html) | [100 kHz, 100 °C](3C95/BP/) |
