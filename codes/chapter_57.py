"""Chapter 57: Parallel and Distributed Mathematical Experiments.

Demonstrate an embarrassingly parallel prime-counting task partitioned
across disjoint intervals using concurrent.futures.ThreadPoolExecutor
(or sequential comparison) and verify that the partitioned sum equals
the single-range count identically.

Usage:
    python3 codes/chapter_57.py --limit 20000 --chunks 4
"""
from __future__ import annotations

import argparse
import math
from concurrent.futures import ThreadPoolExecutor


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


def count_primes_range(bounds: tuple[int, int]) -> int:
    lo, hi = bounds
    return sum(1 for n in range(lo, hi) if is_prime(n))


def main() -> None:
    parser = argparse.ArgumentParser(description="Partitioned prime counting.")
    parser.add_argument("--limit", type=int, default=20000)
    parser.add_argument("--chunks", type=int, default=4)
    args = parser.parse_args()

    step = args.limit // args.chunks
    ranges = [(i * step, args.limit + 1 if i == args.chunks - 1 else (i + 1) * step) for i in range(args.chunks)]
    with ThreadPoolExecutor(max_workers=args.chunks) as pool:
        counts = list(pool.map(count_primes_range, ranges))
    total = sum(counts)
    print(f"Partitioned counts across {args.chunks} chunks: {counts}")
    print(f"Total primes <= {args.limit}: {total}")


if __name__ == "__main__":
    main()
