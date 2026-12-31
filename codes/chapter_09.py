"""Chapter 09: Numerical Stability and Error Analysis.

Demonstrate catastrophic cancellation in the naive quadratic formula
(-b + sqrt(b^2 - 4ac)) / (2a) versus the numerically stable Citardauq form
2c / (-b - sqrt(b^2 - 4ac)), compared against a high-precision Decimal reference.

Usage:
    python3 codes/chapter_09.py
"""
from __future__ import annotations

import math
from decimal import Decimal, localcontext


def naive_root(a: float, b: float, c: float) -> float:
    return (-b + math.sqrt(b * b - 4.0 * a * c)) / (2.0 * a)


def stable_root(a: float, b: float, c: float) -> float:
    disc = math.sqrt(b * b - 4.0 * a * c)
    return (2.0 * c) / (-b - disc)


def reference_root(a: int, b: int, c: int, prec: int = 80) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = prec
        da, db, dc = Decimal(a), Decimal(b), Decimal(c)
        disc = (db * db - 4 * da * dc).sqrt()
        return (2 * dc) / (-db - disc)


def main() -> None:
    a, c = 1, 1
    print(f"{'b':>10} {'naive_rel_err':>16} {'stable_rel_err':>16}")
    print("-" * 46)
    for exp in (2, 4, 6, 8):
        b = 10 ** exp
        ref = float(reference_root(a, b, c))
        rn = naive_root(float(a), float(b), float(c))
        rs = stable_root(float(a), float(b), float(c))
        en = abs(rn - ref) / abs(ref)
        es = abs(rs - ref) / abs(ref)
        print(f"{b:>10} {en:>16.3e} {es:>16.3e}")


if __name__ == "__main__":
    main()
