"""Chapter 26: Experimental Polynomial Algebra.

Compute cyclotomic polynomials Phi_n(x) over Z up to n = 12 (or user limit),
illustrating the surprising appearance of coefficient -2 at Phi_105(x).

Usage:
    python3 codes/chapter_26.py --max-n 12
"""
from __future__ import annotations

import argparse


def poly_div_exact(a: list[int], b: list[int]) -> list[int]:
    """Exact polynomial division a(x) / b(x) over Z (b monic)."""
    rem = a[:]
    da, db = len(a) - 1, len(b) - 1
    q = [0] * (da - db + 1)
    for i in range(da - db, -1, -1):
        c = rem[i + db]
        q[i] = c
        if c:
            for j in range(db + 1):
                rem[i + j] -= c * b[j]
    return q


def cyclotomic(n: int) -> list[int]:
    """Compute coefficients of Phi_n(x) in ascending degree order."""
    cache: dict[int, list[int]] = {}
    for k in range(1, n + 1):
        # x^k - 1
        p = [-1] + [0] * (k - 1) + [1]
        for d in range(1, k):
            if k % d == 0:
                p = poly_div_exact(p, cache[d])
        cache[k] = p
    return cache[n]


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute cyclotomic polynomials.")
    parser.add_argument("--max-n", type=int, default=12)
    args = parser.parse_args()

    for n in range(1, args.max_n + 1):
        c = cyclotomic(n)
        print(f"Phi_{n:<3d} (deg {len(c)-1:2d}): {c}")


if __name__ == "__main__":
    main()
