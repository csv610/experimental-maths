"""Chapter 24: Integer Sequences and the Collatz Conjecture.

Compute Collatz stopping times and peak values for 1 <= n <= limit,
reporting the longest trajectory and highest excursion.

Usage:
    python3 codes/chapter_24.py --limit 1000
"""
from __future__ import annotations

import argparse


def collatz_stats(n: int) -> tuple[int, int]:
    """Return (stopping_time, peak_value) for starting integer n >= 1."""
    steps = 0
    peak = n
    x = n
    while x != 1:
        if x % 2 == 0:
            x //= 2
        else:
            x = 3 * x + 1
        steps += 1
        if x > peak:
            peak = x
    return steps, peak


def main() -> None:
    parser = argparse.ArgumentParser(description="Explore the Collatz 3n+1 map.")
    parser.add_argument("--limit", type=int, default=1000)
    args = parser.parse_args()

    best_steps = (0, 0)
    best_peak = (0, 0)
    for n in range(1, args.limit + 1):
        steps, peak = collatz_stats(n)
        if steps > best_steps[0]:
            best_steps = (steps, n)
        if peak > best_peak[0]:
            best_peak = (peak, n)

    print(f"Collatz statistics for 1 <= n <= {args.limit}:")
    print(f"  Longest stopping time: n={best_steps[1]} ({best_steps[0]} steps)")
    print(f"  Highest peak value:    n={best_peak[1]} (peak={best_peak[0]})")
    print(f"  n=27 example:          {collatz_stats(27)} (steps, peak)")


if __name__ == "__main__":
    main()
