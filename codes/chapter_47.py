"""Chapter 47: Random Walks and Brownian Motion.

Simulate 1D symmetric simple random walks of length N, verifying E[S_N] = 0
and E[S_N^2] = N (diffusive scaling rms ~ sqrt(N)).

Usage:
    python3 codes/chapter_47.py --trials 2000 --seed 7
"""
from __future__ import annotations

import argparse
import math
import random


def main() -> None:
    parser = argparse.ArgumentParser(description="1D symmetric random walk scaling.")
    parser.add_argument("--trials", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    print(f"Symmetric 1D random walk ({args.trials} trials, seed={args.seed}):")
    for n in (100, 400, 1600):
        ends = []
        for _ in range(args.trials):
            s = sum(1 if rng.getrandbits(1) else -1 for _ in range(n))
            ends.append(s)
        mean = sum(ends) / args.trials
        var = sum(x * x for x in ends) / args.trials
        print(f"  N={n:4d}: mean={mean:+.3f}, E[S_N^2]={var:7.1f} (theory={n}), rms={math.sqrt(var):.2f} (sqrt(N)={math.sqrt(n):.2f})")


if __name__ == "__main__":
    main()
