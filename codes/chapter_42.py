"""Chapter 42: Stability and Bifurcation Theory.

Inspect the asymptotic attractor of the logistic map x_{n+1} = r*x_n*(1-x_n)
across key parameter values showing fixed points, period-2, period-4, and chaos.

Usage:
    python3 codes/chapter_42.py
"""
from __future__ import annotations


def orbit_tail(r: float, x0: float = 0.2, burn: int = 500, keep: int = 16) -> list[float]:
    x = x0
    for _ in range(burn):
        x = r * x * (1.0 - x)
    vals = []
    for _ in range(keep):
        x = r * x * (1.0 - x)
        vals.append(round(x, 4))
    return sorted(set(vals))


def main() -> None:
    for r in (0.5, 2.5, 3.2, 3.5, 3.9):
        tail = orbit_tail(r)
        print(f"r = {r:.1f}: distinct tail values ({len(tail):2d}) -> {tail[:8]}")


if __name__ == "__main__":
    main()
