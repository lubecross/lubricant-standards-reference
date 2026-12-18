# Lubricant Standards & Viscosity Reference

An open, vendor-neutral engineering reference for industrial and automotive lubricant viscosity grades, specification families, and OEM claim semantics — maintained by **[LubeCross](https://lubecross.com/en/)** (operated by Teasel AI LLC).

> **Need side-by-side manufacturer PDS comparison or OEM approval lookup?**
> Browse 10,600+ product lines and 26 structured specification programs (734 guides) for free at **[lubecross.com/en/standards/](https://lubecross.com/en/standards/)**.

---

## 1. ISO 3448 Industrial Viscosity Grades (ISO VG)

Standard kinematic viscosity limits at **40 °C** (centistokes, `mm²/s`), ±10% around the midpoint:

| ISO VG | Midpoint (cSt @ 40 °C) | Min (cSt) | Max (cSt) | Typical Industrial Applications |
|---:|---:|---:|---:|---|
| 2 | 2.2 | 1.98 | 2.42 | High-speed spindles |
| 3 | 3.2 | 2.88 | 3.52 | Precision spindles |
| 5 | 4.6 | 4.14 | 5.06 | High-speed bearings |
| 7 | 6.8 | 6.12 | 7.48 | Precision spindles |
| 10 | 10.0 | 9.00 | 11.0 | High-speed spindles, hydraulic |
| 15 | 15.0 | 13.5 | 16.5 | Low-temp hydraulics, air-line |
| 22 | 22.0 | 19.8 | 24.2 | Hydraulic systems, spindles |
| 32 | 32.0 | 28.8 | 35.2 | Hydraulic systems, turbines, compressors |
| 46 | 46.0 | 41.4 | 50.6 | General industrial hydraulics, screw compressors |
| 68 | 68.0 | 61.2 | 74.8 | Heavy hydraulics, reciprocating compressors, bearings |
| 100 | 100 | 90.0 | 110 | Circulating systems, medium-load gears |
| 150 | 150 | 135 | 165 | Industrial enclosed gears, heavy bearings |
| 220 | 220 | 198 | 242 | Heavy-duty enclosed gears (CLP / CKD) |
| 320 | 320 | 288 | 352 | Wind turbine & heavy industrial gearboxes |
| 460 | 460 | 414 | 506 | Slow-speed, high-load industrial gears |
| 680 | 680 | 612 | 748 | Worm gears, extreme-load gearboxes |
| 1000 | 1000 | 900 | 1100 | Open / extra-heavy slow gears |
| 1500 | 1500 | 1350 | 1650 | Ultra-heavy slow-speed gears |

Machine-readable table: [`data/iso-vg-3448.json`](data/iso-vg-3448.json)

---

## 2. Quick CLI Tool (Zero Dependencies)

Classify a measured 40 °C kinematic viscosity into its exact ISO 3448 grade or inspect grade limits:

```bash
# Look up an ISO VG grade
python3 tools/iso_vg_lookup.py --grade 46

# Classify a measured 40 °C kinematic viscosity (cSt)
python3 tools/iso_vg_lookup.py --cst 67.4
```

---

## 3. OEM & Specification Claim Semantics

When comparing manufacturer Product Data Sheets (PDS/TDS), four claim levels must **never** be treated as equivalent:

| Level | Meaning | Engineering Caution |
|---|---|---|
| **Formal OEM Approval** | Formally tested, verified, and listed by the OEM or standards registry (e.g., MB DTFR, ZF TE-ML, API EOLCS, GM dexos) | Highest assurance; verify active registry status and validity period |
| **Meets** | Manufacturer states the formulation meets the technical requirements of the standard | Self-declared by the lubricant blender, not necessarily OEM-listed |
| **Designed-to-Meet** | Formulated with the specification target in mind without formal OEM sign-off | Verify critical equipment warranty requirements before substitution |
| **Recommended / Suitable For** | Manufacturer's general application guidance | Lowest formality; always cross-check viscosity, additives, and seal compatibility |

Read the full provenance & neutrality methodology at **[lubecross.com/en/methodology/](https://lubecross.com/en/methodology/)**.

---

## 4. Major Specification Families Indexed on LubeCross

- **Automotive & Heavy-Duty**: [API](https://lubecross.com/en/standards/), ACEA, ILSAC, JASO, MB DTFR, VW / Audi, BMW Longlife, GM dexos, Cummins CES, Volvo VDS, Caterpillar ECF
- **Transmissions & Drivelines**: [ZF TE-ML](https://lubecross.com/en/standards/), Allison TES, Voith, Ford MERCON, GM DEXRON
- **Industrial Hydraulics, Gears & Food-Grade**: DIN 51524 (HL/HLP/HVLP), DIN 51517 (CLP), ISO 6743, ISO 12925, Bosch Rexroth, AGMA, NSF H1 / 3H

---

## License

MIT License — see [`LICENSE`](LICENSE). Reference tables reflect public ISO 3448 standard boundaries; always consult official equipment manuals and current manufacturer Product Data Sheets before equipment fill decisions.
