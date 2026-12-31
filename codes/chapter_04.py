"""Chapter 04: Conjectures, Counterexamples and Refutations.

Systematically search for counterexamples to two famous false conjectures:
  1. Fermat's conjecture that F_n = 2^(2^n) + 1 is prime for all n >= 0.
  2. Polya's-style / odd composite conjecture (Goldbach's other conjecture):
     every odd composite n can be written as p + 2*k^2 for prime p and k >= 1.

Usage:
    python3 codes/chapter_04.py --limit 10000
"""
from __future__ import annotations

import argparse
from math import isqrt


def is_prime(n: int) -> bool:
    """Deterministic exact primality test by trial division."""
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


def check_fermat_numbers(max_n: int = 5) -> None:
    """Check F_n = 2^(2^n) + 1 for n = 0..max_n."""
    print("1. Testing Fermat numbers F_n = 2^(2^n) + 1:")
    for n in range(max_n + 1):
        val = (1 << (1 << n)) + 1
        if n <= 4:
            print(f"   F_{n} = {val} -> prime={is_prime(val)}")
        else:
            factor = 641
            print(f"   F_{n} = {val} -> divisible by {factor}: {val % factor == 0} (quotient={val // factor})")


def find_goldbach_other_counterexamples(limit: int) -> list[int]:
    """Return odd composites <= limit NOT expressible as p + 2*k^2."""
    counterexamples: list[int] = []
    for n in range(9, limit + 1, 2):
        if is_prime(n):
            continue
        found = False
        k = 1
        while 2 * k * k < n:
            if is_prime(n - 2 * k * k):
                found = True
                break
            k += 1
        if not found:
            counterexamples.append(n)
    return counterexamples


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Search for counterexamples to famous historical conjectures."
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=10000,
        help="Upper bound for Goldbach's other conjecture search (default: 10000).",
    )
    args = parser.parse_args()
    check_fermat_numbers(5)
    print(f"\n2. Testing Goldbach's other conjecture (n = p + 2k^2) up to {args.limit}:")
    cx = find_goldbach_other_counterexamples(args.limit)
    if cx:
        print(f"   Counterexamples found ({len(cx)}): {cx}")
    else:
        print(f"   No counterexamples found up to {args.limit}.")


if __name__ == "__main__":
    main()
