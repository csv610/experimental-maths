"""Chapter 59: Open Mathematical Problems and Research Projects.

Explore aliquot sequences s(n) = sum of proper divisors of n for small
starting values (perfect numbers, amicable pair 220/284, and open starting
value n = 276 truncated to a finite step bound).

Usage:
    python3 codes/chapter_59.py
"""
from __future__ import annotations

import math


def aliquot_sum(n: int) -> int:
    if n <= 1:
        return 0
    total = 1
    r = math.isqrt(n)
    for d in range(2, r + 1):
        if n % d == 0:
            total += d
            if d != n // d:
                total += n // d
    return total


def main() -> None:
    print("1. Perfect number check: s(n) == n")
    for n in (6, 28, 496):
        print(f"   s({n}) = {aliquot_sum(n)}")

    print("\n2. Amicable pair check: s(220) = 284, s(284) = 220")
    print(f"   s(220) = {aliquot_sum(220)}, s(284) = {aliquot_sum(284)}")

    print("\n3. First 12 terms of the open aliquot sequence starting at n = 276:")
    seq = [276]
    for _ in range(11):
        seq.append(aliquot_sum(seq[-1]))
    print("  ", seq)


if __name__ == "__main__":
    main()
