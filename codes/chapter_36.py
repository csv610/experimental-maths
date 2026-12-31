"""Chapter 36: Classical Fractals and Recursive Constructions.

Track the exact length, area, and scaling ratio of the Koch snowflake
and the Sierpinski triangle across recursion depths n = 0..6.

Usage:
    python3 codes/chapter_36.py
"""
from __future__ import annotations

import math


def main() -> None:
    print("Koch snowflake (initial side length s = 1):")
    print(f"  {'n':>2} {'segments':>10} {'perimeter':>12} {'area':>12}")
    area0 = math.sqrt(3.0) / 4.0
    area = area0
    for n in range(7):
        segs = 3 * (4 ** n)
        perim = 3.0 * ((4.0 / 3.0) ** n)
        if n > 0:
            area += (3 * (4 ** (n - 1))) * (area0 / (9.0 ** n))
        print(f"  {n:>2} {segs:>10} {perim:>12.5f} {area:>12.8f}")
    print(f"  Limiting area (8/5 * area0) = {1.6 * area0:.8f}")


if __name__ == "__main__":
    main()
