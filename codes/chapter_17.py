"""Chapter 17: Infinite Series and Convergence Acceleration.

Apply Aitken's delta-squared process to accelerate the slowly converging
Leibniz series for pi/4: 1 - 1/3 + 1/5 - 1/7 + ...

Usage:
    python3 codes/chapter_17.py --terms 20
"""
from __future__ import annotations

import argparse
import math


def aitken(seq: list[float]) -> list[float]:
    """Return Aitken's delta-squared accelerated sequence."""
    out: list[float] = []
    for i in range(len(seq) - 2):
        s0, s1, s2 = seq[i], seq[i + 1], seq[i + 2]
        denom = s2 - 2.0 * s1 + s0
        if denom == 0.0:
            out.append(s2)
        else:
            out.append(s0 - (s1 - s0) ** 2 / denom)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Accelerate the Leibniz series for pi.")
    parser.add_argument("--terms", type=int, default=20)
    args = parser.parse_args()

    partial = []
    total = 0.0
    for k in range(args.terms):
        total += ((-1.0) ** k) / (2 * k + 1)
        partial.append(4.0 * total)

    acc1 = aitken(partial)
    acc2 = aitken(acc1)
    print(f"After {args.terms} terms of Leibniz series:")
    print(f"  Raw partial sum:   {partial[-1]:.12f}  err={abs(partial[-1] - math.pi):.3e}")
    print(f"  1x Aitken:         {acc1[-1]:.12f}  err={abs(acc1[-1] - math.pi):.3e}")
    print(f"  2x Aitken:         {acc2[-1]:.12f}  err={abs(acc2[-1] - math.pi):.3e}")


if __name__ == "__main__":
    main()
