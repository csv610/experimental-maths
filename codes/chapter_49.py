"""Chapter 49: Random Matrix Theory.

Sample 2x2 real symmetric Gaussian Orthogonal Ensemble (GOE) matrices
and verify the Wigner surmise for eigenvalue spacing s = (lambda_2 - lambda_1) / mean:
  P(s) ~ (pi/2) * s * exp(-pi * s^2 / 4)  (level repulsion near s = 0).

Usage:
    python3 codes/chapter_49.py --trials 5000 --seed 17
"""
from __future__ import annotations

import argparse
import math
import random


def main() -> None:
    parser = argparse.ArgumentParser(description="2x2 GOE eigenvalue spacing (Wigner surmise).")
    parser.add_argument("--trials", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=17)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    spacings = []
    for _ in range(args.trials):
        a = rng.gauss(0.0, 1.0)
        d = rng.gauss(0.0, 1.0)
        b = rng.gauss(0.0, 1.0 / math.sqrt(2.0))
        gap = math.sqrt((a - d) ** 2 + 4.0 * b * b)
        spacings.append(gap)

    mean_s = sum(spacings) / len(spacings)
    norm_s = [s / mean_s for s in spacings]
    bins = [0] * 5
    for s in norm_s:
        idx = min(4, int(s / 0.5))
        bins[idx] += 1
    print(f"2x2 GOE normalized eigenvalue spacing histogram ({args.trials} trials, seed={args.seed}):")
    for i, count in enumerate(bins):
        lo, hi = i * 0.5, (i + 1) * 0.5
        label = f"[{lo:.1f}, inf)" if i == 4 else f"[{lo:.1f}, {hi:.1f})"
        print(f"  {label:<12}: {count:4d} ({100*count/args.trials:5.1f}%)")


if __name__ == "__main__":
    main()
