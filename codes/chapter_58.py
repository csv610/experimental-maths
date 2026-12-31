"""Chapter 58: Reproducing Landmark Mathematical Discoveries.

Reproduce Archimedes' classical polygon-doubling bounds for pi starting
from inscribed and circumscribed regular hexagons (n = 6) and doubling up
to n = 6 * 2^12 = 24576 sides.

Usage:
    python3 codes/chapter_58.py
"""
from __future__ import annotations

import math


def main() -> None:
    print("Archimedes' polygon-doubling bounds for pi:")
    print(f"  {'sides':>7} {'lower':>16} {'upper':>16} {'width':>12}")
    # Half-perimeter of inscribed/circumscribed n-gon of unit radius
    a = 2.0 * math.sqrt(3.0)  # circumscribed 6-gon half-perimeter = 6*tan(pi/6)
    b = 3.0                   # inscribed 6-gon half-perimeter = 6*sin(pi/6)
    n = 6
    for _ in range(10):
        print(f"  {n:>7} {b:>16.12f} {a:>16.12f} {a - b:>12.3e}")
        a_next = 2.0 * a * b / (a + b)
        b_next = math.sqrt(a_next * b)
        a, b = a_next, b_next
        n *= 2
    print(f"  math.pi = {math.pi:.12f}")


if __name__ == "__main__":
    main()
