"""Chapter 21: Prime Numbers and Prime Gaps.

Use the Sieve of Eratosthenes to compute prime counts pi(x) compared against
x / ln(x), twin primes, and record-breaking prime gaps up to a limit.

Usage:
    python3 codes/chapter_21.py --limit 10000
"""
from __future__ import annotations

import argparse
import math


def sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if is_p[p]:
            is_p[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [i for i in range(2, limit + 1) if is_p[i]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze primes and prime gaps.")
    parser.add_argument("--limit", type=int, default=10000)
    args = parser.parse_args()

    primes = sieve_primes(args.limit)
    est = args.limit / math.log(args.limit)
    twins = sum(1 for a, b in zip(primes, primes[1:]) if b - a == 2)
    max_gap, gap_pair = max((b - a, (a, b)) for a, b in zip(primes, primes[1:]))

    print(f"Up to {args.limit}:")
    print(f"  pi({args.limit}) = {len(primes)}  (x/ln(x) ~ {est:.1f}, ratio={len(primes)/est:.4f})")
    print(f"  Twin prime pairs: {twins}")
    print(f"  Largest prime gap: {max_gap} between {gap_pair[0]} and {gap_pair[1]}")


if __name__ == "__main__":
    main()
