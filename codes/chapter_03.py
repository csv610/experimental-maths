"""Chapter 03: Mathematical Intuition and Plausible Reasoning.

Investigate Fermat's heuristic and Euler's prime-generating polynomial
n^2 + n + 41, illustrating how plausible patterns on small domains can
either persist far beyond naive expectation or break abruptly.

Usage:
    python3 codes/chapter_03.py --limit 60
"""
from __future__ import annotations

import argparse
from math import isqrt


def is_prime(n: int) -> bool:
    """Return True iff integer n is prime (exact trial division)."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def euler_poly(n: int) -> int:
    """Evaluate Euler's quadratic polynomial f(n) = n^2 + n + 41."""
    return n * n + n + 41


def factor_smallest(n: int) -> int:
    """Return the smallest prime factor of n >= 2."""
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


def analyze_polynomial(limit: int) -> tuple[int, list[tuple[int, int, int]]]:
    """Check f(n) = n^2 + n + 41 for n = 0, 1, ..., limit."""
    prime_count = 0
    composites: list[tuple[int, int, int]] = []
    for n in range(limit + 1):
        val = euler_poly(n)
        if is_prime(val):
            prime_count += 1
        else:
            composites.append((n, val, factor_smallest(val)))
    return prime_count, composites


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Test Euler's prime-generating polynomial f(n) = n^2 + n + 41."
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=60,
        help="Largest non-negative integer n to test (default: 60).",
    )
    args = parser.parse_args()
    if args.limit < 0:
        raise SystemExit("limit must be non-negative")

    prime_count, composites = analyze_polynomial(args.limit)
    total = args.limit + 1
    print(f"Polynomial: f(n) = n^2 + n + 41 on n in [0, {args.limit}]")
    print(f"Tested values: {total} | Primes: {prime_count} ({100 * prime_count / total:.1f}%)")
    if composites:
        print(f"Composites found: {len(composites)}")
        for n, val, spf in composites[:10]:
            print(f"  n={n:3d}: f(n)={val:5d} = {spf} * {val // spf}")
    else:
        print("No composites found in this range (not a proof for all n!).")


if __name__ == "__main__":
    main()
