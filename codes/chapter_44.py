"""Chapter 44: Chaotic Dynamics and Strange Attractors.

Estimate the Lyapunov exponent lambda of the logistic map x -> r*x*(1-x)
across periodic and chaotic regimes, verifying lambda > 0 at r = 4.0
(where the exact value is ln(2) ~ 0.693147).

Usage:
    python3 codes/chapter_44.py
"""
from __future__ import annotations

import math


def lyapunov(r: float, x0: float = 0.314159, burn: int = 500, steps: int = 5000) -> float:
    x = x0
    for _ in range(burn):
        x = r * x * (1.0 - x)
    total = 0.0
    for _ in range(steps):
        d = abs(r * (1.0 - 2.0 * x))
        total += math.log(max(d, 1e-16))
        x = r * x * (1.0 - x)
    return total / steps


def main() -> None:
    print("Lyapunov exponent of logistic map x -> r*x*(1-x):")
    for r in (2.5, 3.2, 3.5, 3.83, 4.0):
        lam = lyapunov(r)
        note = " (exact ln(2) = 0.693147)" if r == 4.0 else ""
        print(f"  r={r:.2f}: lambda = {lam:+.6f}{note}")


if __name__ == "__main__":
    main()
