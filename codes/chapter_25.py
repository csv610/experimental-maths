"""Chapter 25: Zeta Functions and the Distribution of Primes.

Verify Euler's product formula numerically:
  sum_{n=1}^N 1/n^s  ~  prod_{p <= P} 1 / (1 - p^(-s))
for s = 2, 3, 4, linking additive sums over integers to multiplicative
products over prime numbers.

Usage:
    python3 codes/chapter_25.py --s 2 --terms 5000
"""
from __future__ import annotations

import argparse
import math


def sieve_primes(limit: int) -> list[int]:
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if is_p[p]:
            for m in range(p * p, limit + 1, p):
                is_p[m] = False
    return [i for i in range(2, limit + 1) if is_p[i]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify Euler's product formula for zeta(s).")
    parser.add_argument("--s", type=float, default=2.0)
    parser.add_argument("--terms", type=int, default=5000)
    args = parser.parse_args()

    zeta_sum = sum(1.0 / (n ** args.s) for n in range(1, args.terms + 1))
    euler_prod = 1.0
    for p in sieve_primes(args.terms):
        euler_prod /= 1.0 - (p ** (-args.s))

    print(f"s = {args.s}, N = {args.terms}:")
    print(f"  Dirichlet sum: {zeta_sum:.10f}")
    print(f"  Euler product: {euler_prod:.10f}")
    print(f"  Difference:    {abs(zeta_sum - euler_prod):.3e}")
    if args.s == 2.0:
        print(f"  Exact pi^2/6:  {math.pi**2 / 6:.10f}")


if __name__ == "__main__":
    main()
