"""Chapter 28: Integer Partitions and Combinatorial Identities.

Compute the partition function p(n) using Euler's pentagonal number theorem:
  p(n) = sum_{k != 0} (-1)^(k-1) * p(n - k*(3k-1)/2)
and check Ramanujan's famous congruences mod 5, 7, and 11.

Usage:
    python3 codes/chapter_28.py --max-n 60
"""
from __future__ import annotations

import argparse


def partitions(max_n: int) -> list[int]:
    p = [0] * (max_n + 1)
    p[0] = 1
    for n in range(1, max_n + 1):
        total = 0
        k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            g2 = k * (3 * k + 1) // 2
            if g1 > n:
                break
            sign = 1 if (k % 2 == 1) else -1
            total += sign * p[n - g1]
            if g2 <= n:
                total += sign * p[n - g2]
            k += 1
        p[n] = total
    return p


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute p(n) and check Ramanujan congruences.")
    parser.add_argument("--max-n", type=int, default=60)
    args = parser.parse_args()

    p = partitions(args.max_n)
    print(f"p(0..10) = {p[:11]}")
    print(f"p({args.max_n}) = {p[args.max_n]}")
    c5 = all(p[n] % 5 == 0 for n in range(4, args.max_n + 1, 5))
    c7 = all(p[n] % 7 == 0 for n in range(5, args.max_n + 1, 7))
    c11 = all(p[n] % 11 == 0 for n in range(6, args.max_n + 1, 11))
    print(f"Ramanujan congruences up to {args.max_n}:")
    print(f"  p(5k+4)  == 0 (mod 5):  {c5}")
    print(f"  p(7k+5)  == 0 (mod 7):  {c7}")
    print(f"  p(11k+6) == 0 (mod 11): {c11}")


if __name__ == "__main__":
    main()
