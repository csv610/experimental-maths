"""Exhaustively check the finite Goldbach range through a chosen bound."""
from __future__ import annotations

import argparse
import sys


def primes_up_to(limit: int) -> list[bool]:
    """Return a table where table[k] is True exactly when k is prime."""
    prime = [True] * (limit + 1)
    prime[0] = False
    if limit >= 1:
        prime[1] = False

    candidate = 2
    while candidate * candidate <= limit:
        if prime[candidate]:
            for multiple in range(candidate * candidate, limit + 1, candidate):
                prime[multiple] = False
        candidate += 1
    return prime


def goldbach_pairs(n: int, prime: list[bool]) -> list[tuple[int, int]]:
    """Return each unordered prime pair p + q = n once, with p <= q."""
    return [
        (p, n - p)
        for p in range(2, n // 2 + 1)
        if prime[p] and prime[n - p]
    ]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check Goldbach representations for every even n from 4 to LIMIT."
    )
    parser.add_argument(
        "--limit", type=int, default=100,
        help="inclusive upper bound (default: 100; must be at least 4)",
    )
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("--limit must be at least 4")

    prime = primes_up_to(args.limit)
    checked = 0
    total_pairs = 0
    smallest_count: tuple[int, int] | None = None

    for n in range(4, args.limit + 1, 2):
        pairs = goldbach_pairs(n, prime)
        checked += 1
        total_pairs += len(pairs)
        if not pairs:
            print(f"COUNTEREXAMPLE CANDIDATE: n={n} has no pair in the complete search")
            print("Verify the implementation independently before drawing a conclusion.")
            return 1
        if smallest_count is None or len(pairs) < smallest_count[1]:
            smallest_count = (n, len(pairs))
        print(f"n={n:>4}: {len(pairs):>3} pair(s): {pairs}")
        print("       " + "#" * len(pairs))

    print(f"Checked {checked} even integers from 4 through {args.limit}.")
    print(f"Total unordered representations in this range: {total_pairs}.")
    if smallest_count is not None:
        n, count = smallest_count
        print(f"Smallest representation count in this range: {count} at n={n}.")
    print("This finite computation does not prove Goldbach's universal conjecture.")
    print(f"Python version: {sys.version.split()[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
