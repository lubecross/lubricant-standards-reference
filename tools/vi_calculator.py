#!/usr/bin/env python3
"""Zero-dependency ASTM D2270 Viscosity Index (VI) CLI calculator.

Maintained by LubeCross (https://lubecross.com/en/standards/).
Uses exact ASTM D2270 Table 1 data from data/astm-d2270-table1.json (2.0 <= KV100 <= 70.0 cSt)
and exact ASTM D2270 closed-form polynomials for KV100 > 70.0 cSt.
"""
from __future__ import annotations

import argparse
import bisect
import json
import math
import sys
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / 'data' / 'astm-d2270-table1.json'


def _load_table() -> tuple[list[float], list[float], list[float]]:
    doc = json.loads(DATA_PATH.read_text(encoding='utf8'))
    rows = doc['rows']
    return [r[0] for r in rows], [r[1] for r in rows], [r[2] for r in rows]


def _lookup_lh(y: float) -> tuple[float, float]:
    if y < 2.0:
        raise ValueError('ASTM D2270 requires KV100 >= 2.0 cSt (mm^2/s).')
    if y > 70.0:
        l_val = 0.8353 * y * y + 14.67 * y - 216.0
        h_val = 0.1684 * y * y + 11.85 * y - 97.0
        return l_val, h_val
    ys, ls, hs = _load_table()
    idx = bisect.bisect_right(ys, y) - 1
    if ys[idx] == y:
        return ls[idx], hs[idx]
    y0, y1 = ys[idx], ys[idx + 1]
    frac = (y - y0) / (y1 - y0)
    return ls[idx] + frac * (ls[idx + 1] - ls[idx]), hs[idx] + frac * (hs[idx + 1] - hs[idx])


def calculate_vi(kv40: float, kv100: float) -> float:
    if kv40 <= 0 or kv100 <= 0:
        raise ValueError('KV40 and KV100 must be positive numbers.')
    if kv40 <= kv100:
        raise ValueError('KV40 must exceed KV100 for standard lubricating oils.')
    l_val, h_val = _lookup_lh(kv100)
    if kv40 >= h_val:
        return ((l_val - kv40) / (l_val - h_val)) * 100.0
    n_exp = (math.log10(h_val) - math.log10(kv40)) / math.log10(kv100)
    return ((10.0 ** n_exp - 1.0) / 0.00715) + 100.0


def main() -> int:
    parser = argparse.ArgumentParser(description='Calculate ASTM D2270 Viscosity Index from KV40 and KV100 (cSt).')
    parser.add_argument('--kv40', type=float, required=True, help='Kinematic viscosity at 40 °C (mm^2/s or cSt)')
    parser.add_argument('--kv100', type=float, required=True, help='Kinematic viscosity at 100 °C (mm^2/s or cSt)')
    args = parser.parse_args()
    try:
        vi = calculate_vi(args.kv40, args.kv100)
    except ValueError as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    print(f'KV40  : {args.kv40:.2f} cSt @ 40 °C')
    print(f'KV100 : {args.kv100:.2f} cSt @ 100 °C')
    print(f'VI    : {round(vi)} (exact: {vi:.1f}, ASTM D2270)')
    print('Note  : High VI alone does not establish product equivalence; verify base oil, additives, and OEM approvals.')
    print('Ref   : https://lubecross.com/en/standards/')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
