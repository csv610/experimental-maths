"""Chapter 16: Infinite Sequences and Limits.

Compare three convergence rates to a limit:
  1. Algebraic: (1 + 1/n)^n -> e  (O(1/n))
  2. Linear:    Fibonacci ratio F_{n+1}/F_n -> phi
  3. Quadratic: Arithmetic-Geometric Mean (AGM) of (1, 1/sqrt(2))

Usage:
    python3 codes/chapter_16.py
"""
from __future__ import annotations

import math


def main() -> None:
    print("1. (1 + 1/n)^n -> e (slow O(1/n) convergence):")
    for n in (10, 100, 1000, 10000):
        val = (1.0 + 1.0 / n) ** n
        print(f"   n={n:5d}: {val:.10f}  err={abs(val - math.e):.3e}")

    print("\n2. AGM(1, 1/sqrt(2)) (quadratic convergence):")
    a, b = 1.0, 1.0 / math.sqrt(2.0)
    for k in range(1, 6):
        a, b = 0.5 * (a + b), math.sqrt(a * b)
        print(f"   k={k}: a={a:.16f}, b={b:.16f}, gap={abs(a - b):.3e}")


if __name__ == "__main__":
    main()
