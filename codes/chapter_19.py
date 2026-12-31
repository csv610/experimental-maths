"""Chapter 19: Computational Integration and Quadrature.

Compare the composite trapezoidal rule and composite Simpson's rule on
  integral_0^1 4 / (1 + x^2) dx = pi
to observe O(h^2) vs O(h^4) error scaling.

Usage:
    python3 codes/chapter_19.py
"""
from __future__ import annotations

import math
from typing import Callable


def trap(f: Callable[[float], float], a: float, b: float, n: int) -> float:
    h = (b - a) / n
    s = 0.5 * (f(a) + f(b))
    for k in range(1, n):
        s += f(a + k * h)
    return s * h


def simpson(f: Callable[[float], float], a: float, b: float, n: int) -> float:
    if n % 2 != 0:
        raise ValueError("n must be even for Simpson's rule")
    h = (b - a) / n
    s = f(a) + f(b)
    for k in range(1, n):
        s += (4.0 if k % 2 else 2.0) * f(a + k * h)
    return s * h / 3.0


def main() -> None:
    f = lambda x: 4.0 / (1.0 + x * x)
    print(f"{'n':>6} {'trap_err':>14} {'simpson_err':>14}")
    print("-" * 38)
    for n in (4, 8, 16, 32, 64):
        te = abs(trap(f, 0.0, 1.0, n) - math.pi)
        se = abs(simpson(f, 0.0, 1.0, n) - math.pi)
        print(f"{n:>6} {te:>14.3e} {se:>14.3e}")


if __name__ == "__main__":
    main()
