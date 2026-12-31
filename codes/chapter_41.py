"""Chapter 41: Iterative Maps and Fixed Points.

Compare fixed-point iteration x_{n+1} = cos(x_n) (Dottie number, linear
convergence) with Newton's method x_{n+1} = x_n - (cos(x_n) - x_n)/(-sin(x_n) - 1)
(quadratic convergence).

Usage:
    python3 codes/chapter_41.py
"""
from __future__ import annotations

import math


def main() -> None:
    x = 1.0
    print("Fixed-point iteration x_{n+1} = cos(x_n):")
    for k in range(1, 16):
        x = math.cos(x)
        if k in (1, 5, 10, 15):
            print(f"  k={k:2d}: x={x:.12f}, |cos(x)-x|={abs(math.cos(x)-x):.3e}")

    print("\nNewton's method for cos(x) - x = 0:")
    xn = 1.0
    for k in range(1, 6):
        xn = xn - (math.cos(xn) - xn) / (-math.sin(xn) - 1.0)
        print(f"  k={k:2d}: x={xn:.16f}, |cos(x)-x|={abs(math.cos(xn)-xn):.3e}")


if __name__ == "__main__":
    main()
