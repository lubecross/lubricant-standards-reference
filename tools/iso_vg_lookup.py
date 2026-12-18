#!/usr/bin/env python3
"""Zero-dependency ISO 3448 viscosity grade lookup & classifier (40 C cSt)."""

import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "iso-vg-3448.json"


def load_grades() -> list[dict]:
    with DATA_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)["grades"]


def lookup_grade(vg: int) -> dict | None:
    for row in load_grades():
        if row["iso_vg"] == vg:
            return row
    return None


def classify_cst(cst: float) -> dict | None:
    for row in load_grades():
        if row["min"] <= cst <= row["max"]:
            return row
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="ISO 3448 viscosity grade lookup (40 °C cSt)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--grade", type=int, help="ISO VG number (e.g. 32, 46, 68, 220)")
    group.add_argument("--cst", type=float, help="Measured kinematic viscosity at 40 °C (mm²/s)")
    args = parser.parse_args()

    if args.grade is not None:
        row = lookup_grade(args.grade)
        if not row:
            print(f"No standard ISO 3448 grade found for ISO VG {args.grade}.")
            return 1
        print(f"ISO VG {row['iso_vg']}: midpoint {row['midpoint']} cSt (range {row['min']}–{row['max']} cSt @ 40 °C)")
        return 0

    row = classify_cst(args.cst)
    if not row:
        print(f"{args.cst} cSt @ 40 °C falls outside standard ISO 3448 ±10% grade bands.")
        return 1
    print(f"{args.cst} cSt @ 40 °C -> ISO VG {row['iso_vg']} (band {row['min']}–{row['max']} cSt)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
