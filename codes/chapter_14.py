"""Chapter 14: Computational Discovery of Mathematical Identities.

Numerically investigate Euler's Basel sum sum_{k=1}^N 1/k^2 -> pi^2/6
and the alternating series sum_{k=1}^N (-1)^(k+1)/k^2 -> pi^2/12,
and check their exact ratio.

Usage:
    python3 codes/chapter_14.py --terms 10000
"""
from __future__ import annotations

import argparse
import math


def main() -> None:
    parser = argparse.ArgumentParser(description="Explore Basel and related series identities.")
    parser.add_argument("--terms", type=int, default=10000)
    args = parser.parse_args()

    s_pos = sum(1.0 / (k * k) for k in range(1, args.terms + 1))
    s_alt = sum(((-1.0) ** (k + 1)) / (k * k) for k in range(1, args.terms + 1))

    print(f"Partial sums with N = {args.terms}:")
    print(f"  zeta(2) ~ {s_pos:.10f}  (pi^2/6  = {math.pi**2 / 6:.10f}, err={abs(s_pos - math.pi**2 / 6):.3e})")
    print(f"  eta(2)  ~ {s_alt:.10f}  (pi^2/12 = {math.pi**2 / 12:.10f}, err={abs(s_alt - math.pi**2 / 12):.3e})")
    print(f"  Ratio s_alt / s_pos = {s_alt / s_pos:.10f}  (expected 0.5)")


if __name__ == "__main__":
    main()
