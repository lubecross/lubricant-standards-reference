# Lubricant Standards & Viscosity Reference

An open, vendor-neutral engineering reference for industrial and automotive lubricant viscosity grades, specification families, and OEM claim semantics — maintained by **[LubeCross](https://lubecross.com/en/)** (operated by Teasel AI LLC).

> **Need side-by-side manufacturer PDS comparison or OEM approval lookup?**
> Browse **15 brands / 18,252 published product variants** and **26 structured specification programs** for free at **[lubecross.com/en/standards/](https://lubecross.com/en/standards/)**.

---

## 1. Machine-Readable Standard Tables (`data/`)

| Dataset | Standard | Temperature / Test Basis | File |
|---|---|---|---|
| **Industrial Viscosity Grades** | ISO 3448 (`ISO VG 2` – `ISO VG 1500`) | Kinematic viscosity @ 40 °C (±10% band) | [`data/iso-vg-3448.json`](data/iso-vg-3448.json) |
| **Automotive Engine & Gear Grades** | SAE J300 & SAE J306 | Kinematic viscosity @ 100 °C + HTHS @ 150 °C | [`data/sae-j300-j306-grades.json`](data/sae-j300-j306-grades.json) |
| **Grease Consistency Grades** | ASTM D217 / NLGI (`000` – `6`) | 60-stroke worked penetration @ 25 °C (0.1 mm) | [`data/nlgi-consistency-grades.json`](data/nlgi-consistency-grades.json) |

> **Engineering Boundary Note:** Same viscosity grade or same spec citation does **not** establish a "100% direct equivalent". Formulations differ across base oil groups (Group I/II/III, PAO, PAG, ester), additive systems (zinc vs. ashless, active vs. buffered sulfur-phosphorus), elastomer/yellow-metal compatibility, and formal OEM listing validity.

---

## 2. Zero-Dependency CLI Tools (`tools/`)

```bash
# Classify a measured 40 °C kinematic viscosity into its exact ISO 3448 grade
python3 tools/iso_vg_lookup.py --grade 46
python3 tools/iso_vg_lookup.py --cst 67.4

# Calculate ASTM D2270 Viscosity Index (VI) from KV40 and KV100
python3 tools/vi_calculator.py --kv40 46.0 --kv100 6.8
python3 tools/vi_calculator.py --kv40 68.0 --kv100 10.9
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

## 4. Direct Specification Deep-Links on LubeCross

- **Industrial Hydraulics**: [DIN 51524-2 HLP](https://lubecross.com/en/standards/din-51524-2-hlp/) · [Bosch Rexroth RE 90220](https://lubecross.com/en/standards/bosch-rexroth-90220/)
- **Industrial Enclosed Gears**: [DIN 51517-3 CLP](https://lubecross.com/en/standards/din-51517-3-clp/)
- **Automotive Gear & Axle**: [API GL-4](https://lubecross.com/en/standards/api-gl-4/) · [API GL-5](https://lubecross.com/en/standards/api-gl-5/)
- **Automotive OEM Specs**: [MB-Approval 229.52](https://lubecross.com/en/standards/mb-229-52/) · [MB-Approval 326.6](https://lubecross.com/en/standards/mb-326-6/)
- **Full Directory**: [All 26 Specification Programs & 734 Technical Guides](https://lubecross.com/en/standards/)

---

## License

MIT License — see [`LICENSE`](LICENSE). Reference tables reflect public standard boundaries; always consult official equipment manuals and current manufacturer Product Data Sheets before equipment fill decisions.
