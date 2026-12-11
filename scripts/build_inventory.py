#!/usr/bin/env python3
"""Build a one-row-per-material index of the OpenMagnetics core materials.

Reads  sources/openmagnetics/data/core_materials.ndjson
Writes inventory/openmagnetics_core_materials.csv

This only lists what each record contains. It does not change or derive any
material data. Standard library only.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources" / "openmagnetics" / "data" / "core_materials.ndjson"
OUT = ROOT / "inventory" / "openmagnetics_core_materials.csv"


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def points(entries, key):
    """'value@temperatureC' pairs from a list of {key, temperature} dicts."""
    out = []
    for e in as_list(entries):
        if isinstance(e, dict) and key in e:
            t = e.get("temperature")
            out.append(f"{e[key]:g}@{t:g}C" if isinstance(t, (int, float)) else f"{e[key]:g}")
    return "; ".join(out)


def initial_permeability_25c(perm):
    init = perm.get("initial") if isinstance(perm, dict) else None
    best = None
    for e in as_list(init):
        if isinstance(e, (int, float)):
            return e
        if isinstance(e, dict) and "value" in e:
            t = e.get("temperature")
            score = abs(t - 25) if isinstance(t, (int, float)) else 1e9
            if best is None or score < best[0]:
                best = (score, e["value"])
    return "" if best is None else best[1]


def loss_summary(losses):
    methods, fmin, fmax = [], None, None
    default = losses.get("default") if isinstance(losses, dict) else None
    for m in as_list(default):
        if isinstance(m, dict) and "method" in m:
            methods.append(m["method"])
            for r in as_list(m.get("ranges")):
                if isinstance(r, dict):
                    lo, hi = r.get("minimumFrequency"), r.get("maximumFrequency")
                    if isinstance(lo, (int, float)):
                        fmin = lo if fmin is None else min(fmin, lo)
                    if isinstance(hi, (int, float)):
                        fmax = hi if fmax is None else max(fmax, hi)
        elif isinstance(m, (list, dict)):
            methods.append("dataPoints")
    return ", ".join(sorted(set(methods))), fmin, fmax


def main():
    rows = []
    for line in SRC.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = json.loads(line)
        mi = m.get("manufacturerInfo") or {}
        perm = m.get("permeability") or {}
        methods, fmin, fmax = loss_summary(m.get("volumetricLosses"))
        bh = m.get("bhCycle") or []
        bh_temps = sorted({p.get("temperature") for p in bh if isinstance(p, dict) and p.get("temperature") is not None})
        rows.append({
            "name": m.get("name", ""),
            "manufacturer": mi.get("name", ""),
            "material_class": m.get("material", ""),
            "composition": m.get("materialComposition", ""),
            "family": m.get("family", ""),
            "application": ", ".join(as_list(m.get("application"))),
            "initial_permeability_near_25C": initial_permeability_25c(perm),
            "has_complex_permeability": "complex" in perm,
            "has_amplitude_permeability": "amplitude" in perm,
            "saturation_T": points(m.get("saturation"), "magneticFluxDensity"),
            "remanence_T": points(m.get("remanence"), "magneticFluxDensity"),
            "coercive_force_A_per_m": points(m.get("coerciveForce"), "magneticField"),
            "curie_temperature_C": m.get("curieTemperature", ""),
            "density_kg_per_m3": m.get("density", ""),
            "bh_cycle_points": len(bh),
            "bh_cycle_temperatures_C": ", ".join(f"{t:g}" for t in bh_temps),
            "loss_models": methods,
            "loss_fit_min_frequency_Hz": "" if fmin is None else fmin,
            "loss_fit_max_frequency_Hz": "" if fmax is None else fmax,
            "data_sources": ", ".join(sorted({p.get("source", "") for p in as_list(m.get("provenance")) if isinstance(p, dict)})),
            "datasheet_url": mi.get("datasheetUrl", ""),
        })
    rows.sort(key=lambda r: (r["manufacturer"].lower(), r["name"].lower()))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} materials to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
