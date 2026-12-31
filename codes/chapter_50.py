"""Chapter 50: Statistical Scaling and Emergent Mathematical Structures.

Verify the Central Limit Theorem (CLT) empirically by summing n independent
Uniform(0, 1) variables and measuring standardization, skewness, and kurtosis
approaching (0, 0) for a standard Gaussian N(0, 1).

Usage:
    python3 codes/chapter_50.py --trials 5000 --seed 31
"""
from __future__ import annotations

import argparse
import math
import random


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify CLT scaling and moments.")
    parser.add_argument("--trials", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=31)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    print(f"CLT standardization of sum of n Uniform(0,1) variables ({args.trials} trials):")
    for n in (1, 2, 6, 12):
        # Mean = n/2, Var = n/12
        zs = [(sum(rng.random() for _ in range(n)) - 0.5 * n) / math.sqrt(n / 12.0) for _ in range(args.trials)]
        mean = sum(zs) / args.trials
        var = sum((z - mean) ** 2 for z in zs) / args.trials
        kurt = sum((z - mean) ** 4 for z in zs) / (args.trials * var * var)
        print(f"  n={n:2d}: mean={mean:+.3f}, var={var:.3f}, kurtosis={kurt:.3f} (Gaussian=3.0)")


if __name__ == "__main__":
    main()
