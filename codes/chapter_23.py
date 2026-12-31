"""Chapter 23: Diophantine Equations.

Search for:
  1. Ramanujan's taxicab number (smallest integer expressible as a sum of
     two positive cubes in two distinct ways: 1729 = 1^3+12^3 = 9^3+10^3).
  2. Fundamental solutions to Pell's equation x^2 - D*y^2 = 1 for small D.

Usage:
    python3 codes/chapter_23.py
"""
from __future__ import annotations

import math
from collections import defaultdict


def find_taxicab(max_base: int = 20) -> list[tuple[int, list[tuple[int, int]]]]:
    sums: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for a in range(1, max_base + 1):
        for b in range(a, max_base + 1):
            sums[a**3 + b**3].append((a, b))
    return sorted((n, pairs) for n, pairs in sums.items() if len(pairs) >= 2)


def solve_pell(d: int, max_y: int = 10000) -> tuple[int, int] | None:
    if math.isqrt(d) ** 2 == d:
        return None
    for y in range(1, max_y + 1):
        x2 = d * y * y + 1
        x = math.isqrt(x2)
        if x * x == x2:
            return (x, y)
    return None


def main() -> None:
    taxi = find_taxicab(20)
    print("Taxicab numbers (two distinct sums of two cubes):")
    for n, pairs in taxi[:3]:
        print(f"  {n}: {pairs}")

    print("\nFundamental solutions to Pell's equation x^2 - D*y^2 = 1:")
    for d in (2, 3, 5, 7, 13):
        sol = solve_pell(d)
        print(f"  D={d:2d}: {sol}")


if __name__ == "__main__":
    main()
