"""Chapter 46: Monte Carlo Methods.

Estimate the integral I = integral_0^1 exp(-x^2) dx using plain Monte Carlo
versus antithetic variates (variance reduction), comparing empirical errors
with fixed seed.

Usage:
    python3 codes/chapter_46.py --samples 10000 --seed 101
"""
from __future__ import annotations

import argparse
import math
import random


def main() -> None:
    parser = argparse.ArgumentParser(description="Monte Carlo integration with variance reduction.")
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=101)
    args = parser.parse_args()

    # Reference value sqrt(pi)/2 * erf(1)
    ref = 0.5 * math.sqrt(math.pi) * math.erf(1.0)
    rng = random.Random(args.seed)
    xs = [rng.random() for _ in range(args.samples)]
    plain = sum(math.exp(-x * x) for x in xs) / args.samples
    half = args.samples // 2
    anti = sum(0.5 * (math.exp(-x * x) + math.exp(-(1.0 - x) ** 2)) for x in xs[:half]) / half

    print(f"Reference integral_0^1 exp(-x^2) dx = {ref:.8f}")
    print(f"  Plain MC      ({args.samples} evals): {plain:.8f}  err={abs(plain - ref):.3e}")
    print(f"  Antithetic MC ({2*half} evals): {anti:.8f}  err={abs(anti - ref):.3e}")


if __name__ == "__main__":
    main()
