"""Chapter 06: Python for Mathematical Research.

Demonstrate exact rational arithmetic (fractions.Fraction), arbitrary-precision
integers, memoized recursion (functools.lru_cache), and exact verification of
the sum-of-cubes identity: (sum_{k=1}^n k)^2 == sum_{k=1}^n k^3.

Usage:
    python3 codes/chapter_06.py --limit 25
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache


@lru_cache(maxsize=None)
def harmonic(n: int) -> Fraction:
    """Return the exact n-th harmonic number H_n as a Fraction."""
    if n <= 0:
        return Fraction(0)
    return harmonic(n - 1) + Fraction(1, n)


def verify_sum_of_cubes(limit: int) -> bool:
    """Check Nicomachus's theorem for 1 <= n <= limit using exact integers."""
    for n in range(1, limit + 1):
        lhs = sum(k * k * k for k in range(1, n + 1))
        s = n * (n + 1) // 2
        if lhs != s * s:
            print(f"Counterexample at n={n}: {lhs} != {s * s}")
            return False
    return True


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Exact Python primitives for mathematical research."
    )
    parser.add_argument("--limit", type=int, default=25, help="Upper bound n (default: 25).")
    args = parser.parse_args()

    ok = verify_sum_of_cubes(args.limit)
    print(f"Nicomachus identity verified for 1 <= n <= {args.limit}: {ok}")
    print(f"Exact harmonic numbers:")
    for n in (1, 5, 10, min(args.limit, 20)):
        h = harmonic(n)
        print(f"  H_{n:<2d} = {h} (~ {float(h):.10f})")


if __name__ == "__main__":
    main()
