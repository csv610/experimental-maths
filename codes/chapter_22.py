"""Chapter 22: Modular Arithmetic and Congruences.

Verify Fermat's Little Theorem (a^(p-1) == 1 mod p), detect Carmichael numbers
(composite numbers n where a^(n-1) == 1 mod n for all gcd(a, n) == 1),
such as 561, 1105, and 1729.

Usage:
    python3 codes/chapter_22.py --limit 2000
"""
from __future__ import annotations

import argparse
import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


def is_carmichael(n: int) -> bool:
    if n < 2 or is_prime(n):
        return False
    for a in range(2, n):
        if math.gcd(a, n) == 1 and pow(a, n - 1, n) != 1:
            return False
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Find Carmichael numbers.")
    parser.add_argument("--limit", type=int, default=2000)
    args = parser.parse_args()

    found = [n for n in range(9, args.limit + 1, 2) if is_carmichael(n)]
    print(f"Carmichael numbers up to {args.limit}: {found}")
    for c in found:
        print(f"  n={c}: 2^(n-1) mod n = {pow(2, c - 1, c)}")


if __name__ == "__main__":
    main()
