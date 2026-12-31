"""Chapter 51: Mathematical Coincidences and False Conjectures.

Inspect famous near-miss coincidences with high precision Decimal arithmetic:
  1. Ramanujan's almost-integer: exp(pi * sqrt(163)) ~ 640320^3 + 744
  2. pi^3 ~ 31 (and e^pi - pi ~ 20)
  3. Moser's circle problem: 1, 2, 4, 8, 16, 31 (not 32!)

Usage:
    python3 codes/chapter_51.py
"""
from __future__ import annotations

import math
from decimal import Decimal, localcontext


def main() -> None:
    print("1. Moser's circle regions formula C(n,4) + C(n,2) + 1:")
    print("  n=1..6:", [math.comb(n, 4) + math.comb(n, 2) + 1 for n in range(1, 7)])

    print("\n2. Famous near-misses (always check more digits!):")
    print(f"  e^pi - pi = {math.exp(math.pi) - math.pi:.10f}  (near 20, NOT equal)")
    print(f"  pi^3      = {math.pi**3:.10f}  (near 31, NOT equal)")
    with localcontext() as ctx:
        ctx.prec = 40
        # High-precision pi for Ramanujan's constant
        pi = Decimal("3.141592653589793238462643383279502884197")
        val = (pi * Decimal(163).sqrt()).exp()
        target = Decimal(640320 ** 3 + 744)
        print(f"  exp(pi*sqrt(163)) - (640320^3 + 744) = {val - target:.6e}")


if __name__ == "__main__":
    main()
